# pb1d.py (30 Nov 2026): self-consistent quasi-1D Poisson-Boltzmann profile of the gated Al/Ge spike, including the
# mobile holes that the small hole barrier puts next to the metal and the electrons in the channel.
# u'' - (u - dpsi)/lam_g^2 = -(q/eps)(p - n),  p = Nv exp(-(phip+u)/kT), n = Nc exp(-(phin-u)/kT),  u(0)=0.
# Ec = phin - u. Compares the reading with the charge-free exponential profile and finds lambda_eff.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, sys, json
sys.path.insert(0,os.path.join(HERE,'..','validation')); sys.path.insert(0,os.path.join(HERE,'..','validation'))
from model import trans, Eg
from qmt import C, kB
from nw2d_leff import reading_curr, lam_eff as _le
QE=18.095  # q/eps0 in V nm
def solve_u(dpsi,T,phin,lam_g=15.2,eps=16.0,Nc300=1.04e19,Nv300=6.0e18,L=150.,n=3000):
    kT=kB*T; phip=Eg(T)-phin
    z=np.concatenate([np.linspace(0,10,n//2,endpoint=False),np.linspace(10,L,n//2)])
    Nc=Nc300*(T/300)**1.5*1e-21; Nv=Nv300*(T/300)**1.5*1e-21  # nm^-3
    u=dpsi*(1-np.exp(-z/lam_g))
    for it in range(100):
        p=Nv*np.exp(np.clip(-(phip+u)/kT,-200,50)); nn=Nc*np.exp(np.clip(-(phin-u)/kT,-200,50))
        # residual on interior nodes, nonuniform 3-point Laplacian
        h1=np.diff(z)[:-1]; h2=np.diff(z)[1:]
        lap=2*(h1*u[2:]-(h1+h2)*u[1:-1]+h2*u[:-2])/(h1*h2*(h1+h2))
        Fr=lap-(u[1:-1]-dpsi)/lam_g**2+QE/eps*(p[1:-1]-nn[1:-1])
        dF=-QE/eps*(p[1:-1]+nn[1:-1])/kT   # d(p-n)/du * QE/eps: dp/du=-p/kT, dn/du=+n/kT
        main=-2/(h1*h2)-1/lam_g**2+dF; lo=2/(h2*(h1+h2)); up=2/(h1*(h1+h2))
        import scipy.sparse as sp, scipy.sparse.linalg as spla
        N=len(main); A=sp.diags([lo[1:],main,up[:-1]],[-1,0,1],format='csc')
        du=spla.spsolve(A,-Fr)
        step=np.clip(du,-0.05,0.05); u[1:-1]+=step
        if np.abs(du).max()<1e-9: break
    return z,u
def reading_profile(T_list,dpsi,phin,lam_g,ms=0.12,with_charge=True):
    Ts=np.array(T_list); y=[]
    psi=phin-dpsi; E=np.linspace(psi+1e-4,phin+40*kB*400,1500)
    f=lambda e,kT:1/(1+np.exp(np.clip(e/kT,-200,200)))
    for TT in Ts:
        z,u=solve_u(dpsi,TT,phin,lam_g) if with_charge else (np.linspace(0,150,3000),dpsi*(1-np.exp(-np.linspace(0,150,3000)/lam_g)))
        V=phin-u; dz=np.diff(z); Vm=0.5*(V[1:]+V[:-1])
        kap=np.sqrt(np.clip(C*ms*(Vm[None,:]-E[:,None]),0,None)); Tr=np.exp(-2*(kap*dz[None,:]).sum(1))
        Tr[E>=V.max()]=1; Tr[E<=V[-1]]=0
        kT=kB*TT; y.append(np.log(np.trapezoid(Tr*(f(E,kT)-f(E+0.1,kT)),E)/TT))
    return -np.polyfit(1/(kB*Ts),np.array(y),1)[0]
if __name__=="__main__":
    Ts=[295,320,340,360,380,400.]; out=[]
    for phin in [0.57,0.62,0.66]:
        for lam_g in [15.2,8.0]:
            for dpsi in [0.2,0.4]:
                z,u=solve_u(dpsi,345,phin,lam_g)
                slope_top=(u[1]-u[0])/(z[1]-z[0]); 
                Ea=reading_profile(Ts,dpsi,phin,lam_g); Ea0=reading_profile(Ts,dpsi,phin,lam_g,with_charge=False)
                # lambda_eff relative to phi=phin
                import nw2d_leff as M; M.phi=phin; le=M.lam_eff(Ea,dpsi); le0=M.lam_eff(Ea0,dpsi)
                r=dict(phin=phin,phip345=float(Eg(345)-phin),lam_g=lam_g,dpsi=dpsi,top_len=dpsi/slope_top,Ea=Ea,Ea_nocharge=Ea0,lam_eff=le,lam_eff_nocharge=le0)
                out.append(r); print({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()},flush=True)
    json.dump(out,open('pb1d.json','w'),indent=1)
