# nw2d_leff.py (30 Nov 2026): effective screening length of the 2D junction profile. For each radius the band edge
# along z is Ec = phi - dpsi*u(r,z); WKB transmission along z (quasi-1D per radius), current weighted by 2 pi r dr,
# ln(I/T) reading 295-400 K at fixed far-field band bending dpsi; lambda_eff = length of the 1D exponential spike that
# gives the same reading.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,os.path.join(HERE,'..','validation')); sys.path.insert(0,os.path.join(HERE,'..','validation'))
from nw2d import solve
from model import trans
from qmt import C, kB
Ts=np.array([295,320,340,360,380,400.]); VD=0.1; ms=0.12; phi=0.6
f=lambda e,kT:1/(1+np.exp(np.clip(e/kT,-200,200)))
def reading_curr(E,Tr):
    y=[]
    for TT in Ts:
        kT=kB*TT; y.append(np.log(np.trapezoid(Tr*(f(E,kT)-f(E+VD,kT)),E)/TT))
    return -np.polyfit(1/(kB*Ts),np.array(y),1)[0]
def wkbT_profile(E,zz,V):
    dz=np.diff(zz); Vm=0.5*(V[1:]+V[:-1])
    kap=np.sqrt(np.clip(C*ms*(Vm[None,:]-E[:,None]),0,None))
    S=2*(kap*dz[None,:]).sum(1); T=np.exp(-S)
    T[E>=V.max()]=1.0; T[E<=V[-1]]=0.0
    return T
def multi_reading(r,z,u,R,dpsi):
    j0=np.argmin(abs(z)); zz=z[j0:]; psi=phi-dpsi
    E=np.linspace(psi+1e-4,phi+40*kB*400,1500)
    rin=r[r<=R+1e-9]; w=2*np.pi*np.maximum(rin,0.25/4)  # area weights
    Ttot=np.zeros_like(E)
    for i,rr in enumerate(rin):
        V=phi-dpsi*u[i,j0:]
        Ttot+=w[i]*wkbT_profile(E,zz,V)
    return reading_curr(E,Ttot/w.sum())
def lam_eff(Ea,dpsi):
    psi=phi-dpsi; E=np.linspace(psi+1e-4,phi+40*kB*400,1500)
    lo,hi=0.2,300.
    for _ in range(40):
        mid=np.sqrt(lo*hi); Eam=reading_curr(E,trans(E,phi,psi,mid,ms))
        if Eam<Ea: lo=mid   # thicker spike reads higher
        else: hi=mid
    return np.sqrt(lo*hi)
if __name__=="__main__":
    out=[]
    for tox,zg in [(13.5,0.0),(13.5,-20.0),(13.5,10.0),(5.0,0.0),(20.0,0.0),(5.0,-20.0)]:
        R=17.5; r,z,u=solve(R=R,tox=tox,zg=zg)
        for dpsi in [0.2,0.4]:
            Ea=multi_reading(r,z,u,R,dpsi); le=lam_eff(Ea,dpsi)
            # axis-only reading
            j0=np.argmin(abs(z)); psi=phi-dpsi; E=np.linspace(psi+1e-4,phi+40*kB*400,1500)
            Eax=reading_curr(E,wkbT_profile(E,z[j0:],phi-dpsi*u[0,j0:]))
            out.append(dict(tox=tox,zg=zg,dpsi=dpsi,Ea_multi=Ea,lam_eff=le,Ea_axis=Eax))
            print(f"tox {tox:5.1f} zg {zg:+6.1f} dpsi {dpsi:.2f}: reading all radii {Ea:.3f} (axis only {Eax:.3f})  lambda_eff {le:.1f} nm",flush=True)
    json.dump(out,open('nw2d_leff.json','w'),indent=1)
