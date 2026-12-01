# nw2d_pb.py (30 Nov 2026): SELF-CONSISTENT 2D (axisymmetric) Poisson-Boltzmann electrostatics of the gated Al/Ge
# junction, with mobile electrons and holes, solved at every temperature of the window; then the EXACT Schrodinger
# transmission (v9/qmt.py) through the band profile along z at every radius, area-weighted, read as ln(I/T) over
# 295-400 K. Compared with: (i) the charge-free (Laplace) profile at the same gate value, (ii) Eq. (12) at the
# surrounding-gate length of Eq. (8) with the actual band bending (no fitting), (iii) general-profile WKB (Tolman mean
# with the WKB exponent of the actual profile at each radius; the tool's general-profile mode).
# Ec in eV relative to the metal Fermi level: Ec = phi_n on the metal lead (z<=0, r<=R), Ec = Ug on the gate
# (r = R+tox, z >= zg); div(eps grad Ec) = (q/eps0)(p - n) in the Ge, = 0 in the oxide.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla, json, sys, time
sys.path.insert(0,os.path.join(HERE,'..','validation')); sys.path.insert(0,os.path.join(HERE,'..','validation'))
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from qmt import T_of_E, C, kB
from model import Eg
from gexact import g as gx
QE=18.095   # q/eps0 in V nm
hbar=1.054571817e-34; m0=9.1093837e-31; q=1.602176634e-19
Ts=np.array([295,320,340,360,380,400.]); VD=0.1; ms=0.12
f=lambda e,kT:1/(1+np.exp(np.clip(e/kT,-200,200)))
def build(R=17.5,tox=13.5,eps_s=16.0,eps_ox=9.0,zg=0.0,zmin=-40.0,zmax=200.0,h=0.25):
    rmax=R+tox; nr=int(round(rmax/h))+1; nz=int(round((zmax-zmin)/h))+1
    r=np.linspace(0,rmax,nr); z=np.linspace(zmin,zmax,nz)
    Rg,Zg=np.meshgrid(r,z,indexing='ij')
    eps=np.where(Rg<=R+1e-9,eps_s,eps_ox)
    metal=(Zg<=0)&(Rg<=R+1e-9); gate=(np.isclose(Rg,rmax))&(Zg>=zg)
    fixed=metal|gate; free=~fixed
    idx=-np.ones((nr,nz),int); idx[free]=np.arange(free.sum()); N=int(free.sum())
    rows=[];cols=[];data=[]; brow=[];bcol=[];bdat=[]   # A_ff and A_f,fixed (fixed nodes numbered by flat index)
    hm=lambda a,c: 2*a*c/(a+c)
    I,J=np.nonzero(free)
    for i,j in zip(I,J):
        k=idx[i,j]; diag=0.0; nb=[]
        if i==0: nb.append((1,j,4*hm(eps[0,j],eps[1,j])/h**2))
        else:
            if i<nr-1: nb.append((i+1,j,hm(eps[i,j],eps[i+1,j])*(r[i]+h/2)/(r[i]*h**2)))
            nb.append((i-1,j,hm(eps[i,j],eps[i-1,j])*(r[i]-h/2)/(r[i]*h**2)))
        for jj in (j-1,j+1):
            if 0<=jj<nz: nb.append((i,jj,0.5*(eps[i,j]+eps[i,jj])/h**2))
        for ii,jj,w in nb:
            diag-=w
            if fixed[ii,jj]: brow.append(k); bcol.append(ii*nz+jj); bdat.append(w)
            else: rows.append(k); cols.append(idx[ii,jj]); data.append(w)
        rows.append(k); cols.append(k); data.append(diag)
    A=sp.csr_matrix((data,(rows,cols)),shape=(N,N)); B=sp.csr_matrix((bdat,(brow,bcol)),shape=(N,nr*nz))
    semi=((Rg<=R+1e-9)&(Zg>0))[free]
    return dict(r=r,z=z,A=A,B=B,free=free,metal=metal,gate=gate,semi=semi,R=R,nr=nr,nz=nz)
def solve(G,phin,Ug,T,charge=True,U0=None):
    kT=kB*T; Nc=1.04e19*(T/300)**1.5*1e-21; Nv=6.0e18*(T/300)**1.5*1e-21; eg=Eg(T)
    val=np.zeros((G['nr'],G['nz'])); val[G['metal']]=phin; val[G['gate']]=Ug
    b=-(G['B']@val.ravel())
    if U0 is None: U=spla.spsolve(G['A'].tocsc(),b)
    else: U=U0.copy()
    s=G['semi']
    if charge:
        for it in range(200):
            n=Nc*np.exp(np.clip(-U/kT,-300,60)); p=Nv*np.exp(np.clip(-(eg-U)/kT,-300,60))
            F=G['A']@U-b-QE*np.where(s,p-n,0.0)
            J=G['A']-sp.diags(np.where(s,QE*(n+p)/kT,0.0))
            dU=spla.spsolve(J.tocsc(),-F); U+=np.clip(dU,-0.05,0.05)
            if np.abs(dU).max()<1e-8: break
    full=val.copy(); full[G['free']]=U
    return full,U
def profiles(G,full):
    r,z=G['r'],G['z']; j0=np.argmin(abs(z)); rin=np.where(r<=G['R']+1e-9)[0]
    return r[rin],z[j0:],full[rin][:,j0:]
def qm_current(zz,prof,E):
    # refine: 0.05 nm slices over the first 60 nm, then the 0.25 nm grid
    zf=np.concatenate([np.arange(0,60,0.05),zz[zz>=60]])
    Vf=np.interp(zf,zz,prof); xe=np.append(zf,zf[-1]); Vm=np.append(0.5*(Vf[1:]+Vf[:-1]),Vf[-1])
    return T_of_E(E,xe,Vm,ms,1.0,11.7)
def wkb_T(zz,prof,E):
    dz=np.diff(zz); Vm=0.5*(prof[1:]+prof[:-1])
    kap=np.sqrt(np.clip(C*ms*(Vm[None,:]-E[:,None]),0,None)); Tr=np.exp(-2*(kap*dz[None,:]).sum(1))
    Tr[E>=prof.max()]=1.0; Tr[E<=prof[-1]]=0.0; return Tr
def reading(G,phin,Ug,charge,mode='qm'):
    y=[]; psis=[]; U=None
    for T in Ts:
        full,U=solve(G,phin,Ug,T,charge,None)
        rr,zz,P=profiles(G,full); kT=kB*T
        psis.append(P[0,-1])
        E=np.linspace(P[:,-1].min()+1e-4,phin+40*kB*400,1200)
        w=2*np.pi*np.maximum(rr,G['r'][1]/4); I=0.0
        for k in range(len(rr)):
            Tr=qm_current(zz,P[k],E) if mode=='qm' else wkb_T(zz,P[k],E)
            I+=w[k]*np.trapezoid(Tr*(f(E,kT)-f(E+VD,kT)),E)
        y.append(np.log(I/w.sum()/T))
    return float(-np.polyfit(1/(kB*Ts),np.array(y),1)[0]), [float(v) for v in psis]
def eq12(phin,dpsi,lam,T=345.0):
    kT=kB*T; ell=hbar/np.sqrt(8*ms*m0*kT*q)*1e9; Th=ell*dpsi/(kT*lam); D=dpsi/kT
    return phin-kT*gx(Th,D)-VD/(np.exp(VD/kT)-1)
def lam_fit(phin,dpsi,target):
    lo,hi=0.3,500.
    for _ in range(50):
        mid=np.sqrt(lo*hi)
        if eq12(phin,dpsi,mid)<target: lo=mid
        else: hi=mid
    return float(np.sqrt(lo*hi))
def lam_gaa(d,tox,es=16,eo=9): return float(np.sqrt((2*es*d**2*np.log(1+2*tox/d)+eo*d**2)/(16*eo)))   # Eq. (8)
if __name__=="__main__":
    phin=float(sys.argv[1]) if len(sys.argv)>1 else 0.57
    toxs=[float(a) for a in sys.argv[2].split(',')] if len(sys.argv)>2 else [13.5]
    dpsis=[float(a) for a in sys.argv[3].split(',')] if len(sys.argv)>3 else [0.30,0.45]
    out=[]
    for tox in toxs:
        G=build(tox=tox); lg=lam_gaa(35,tox)
        for dl in dpsis:
            Ug=phin-dl; t=time.time()
            Eqm,ps=reading(G,phin,Ug,True,'qm'); Ewkb,_=reading(G,phin,Ug,True,'wkb')
            E0,ps0=reading(G,phin,Ug,False,'qm')
            dps=phin-np.mean(ps)          # actual far-field band bending on the axis (mean over the window)
            e12=eq12(phin,dps,lg)
            r=dict(phin=phin,tox=tox,dpsi_gate=dl,dpsi_actual=float(dps),psi_ch_295_400=[ps[0],ps[-1]],
                   read_exact_sc=Eqm,read_wkb_general_sc=Ewkb,read_exact_laplace=E0,lam_gaa=lg,read_eq12_lamgaa=float(e12),
                   lam_eff_sc=lam_fit(phin,dps,Eqm),lam_eff_laplace=lam_fit(phin,dl,E0),secs=time.time()-t)
            out.append(r); print(json.dumps({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()}),flush=True)
    json.dump(out,open(f'nw2d_pb_{phin:.2f}_{"_".join(str(t) for t in toxs)}.json','w'),indent=1)
