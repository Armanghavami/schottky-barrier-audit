# sweep.py (30 Nov 2026): generality test of Eq. (12) against the exact Schrodinger transmission (qmt.py).
# One carrier at fixed band bending; varies barrier, band bending, screening length, mass, temperature window and
# spike shape. For each case: exact-QM reading, exact-WKB reading of the same shape (the general form of the rule),
# and the closed exponential-spike map Eq. (12) with Theta from the field at the top and D = dpsi/kT,
# plus the drain factor of Appendix A. Readings are ln(I/T) Arrhenius slopes, Landauer window, V_D = 0.1 V.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys, itertools
from multiprocessing import Pool
sys.path.insert(0,os.path.join(HERE,'..','validation')); sys.path.insert(0,os.path.join(HERE,'..','validation'))
from qmt import T_of_E, kB, C
from gexact import g as gx
hbar=1.054571817e-34; m0=9.1093837e-31; q=1.602176634e-19
VD=0.1
TW={'cryo':np.array([80,100,120,140,160.]),'low':np.array([200,225,250,275,300.]),
    'mid':np.array([295,320,340,360,380,400.]),'high':np.array([400,425,450,475,500.])}
def fermi(e,kT): return 1/(1+np.exp(np.clip(e/kT,-300,300)))
def profile(shape,phi,dpsi,lam,eps_r=16.0,x0=0.1):
    psi=phi-dpsi
    if shape in('exp','expIF'):
        L=lam*np.log(max(dpsi,1e-6)/1e-5) if dpsi>1e-5 else 5*lam
    elif shape=='tri': L=lam*1.02
    elif shape=='par': L=2*lam*1.01
    dx=min(lam/60,0.1); n=max(int(np.ceil(L/dx)),50)
    xe=np.linspace(0,L,n+1); xm=0.5*(xe[1:]+xe[:-1])
    if shape=='exp': V=psi+dpsi*np.exp(-xm/lam)
    elif shape=='expIF': V=psi+dpsi*np.exp(-xm/lam)-1.44/(4*eps_r*(xm+x0))
    elif shape=='tri': V=np.maximum(phi-dpsi/lam*xm,psi)
    elif shape=='par': V=np.where(xm<2*lam,psi+dpsi*(1-xm/(2*lam))**2,psi)
    if shape=='expIF':  # add a long flat tail so the image term has decayed (channel reference = psi)
        Lt=max(L,40.); xe2=np.linspace(L,Lt+L,int(np.ceil(Lt/0.1))+1)[1:]; xm2=0.5*(np.append(L,xe2[:-1])+xe2)
        V2=psi+dpsi*np.exp(-xm2/lam)-1.44/(4*eps_r*(xm2+x0)); xe=np.append(xe,xe2); V=np.append(V,V2)
    xe=np.append(xe,xe[-1]); V=np.append(V,psi)
    return xe,V
def wkb_T(E,xe,V,ms):
    xm=0.5*(xe[1:]+xe[:-1]); d=np.diff(xe); Vm=V[:-1]; dd=d[:len(Vm)]
    T=np.zeros_like(E); top=Vm.max(); psi=V[-1]
    for i0 in range(0,len(E),200):
        Es=E[i0:i0+200,None]
        kap=np.sqrt(np.clip(C*ms*(Vm[None,:]-Es),0,None))
        S=2*(kap*dd[None,:]).sum(1)
        T[i0:i0+200]=np.exp(-S)
    T=np.where(E>=top,1.0,T); T=np.where(E<=psi,0.0,T)
    return T
def reading(E,Tr,Ts):
    y=[]
    for TT in Ts:
        kT=kB*TT; I=np.trapezoid(Tr*(fermi(E,kT)-fermi(E+VD,kT)),E); y.append(np.log(max(I,1e-300)/TT))
    return -np.polyfit(1/(kB*Ts),np.array(y),1)[0]
def one(args):
    shape,phi,frac,lam,ms,tw=args
    dpsi=frac*phi; psi=phi-dpsi; Ts=TW[tw]
    xe,V=profile(shape,phi,dpsi,lam)
    top=V.max(); kTx=kB*Ts.max()
    E=np.linspace(psi+1e-5,top+35*kTx,2500)
    Tq=T_of_E(E,xe,V,ms,1.0,11.7); Tw=wkb_T(E,xe,V,ms)
    Eaq=reading(E,Tq,Ts); Eaw=reading(E,Tw,Ts)
    Tbar=1/np.mean(1/Ts); kT=kB*Tbar
    ell=hbar/np.sqrt(8*ms*m0*kT*q)*1e9
    F=dpsi/lam   # field at the top (same for exp, tri, par by construction)
    Th=ell*F/kT; D=dpsi/kT
    drain=-VD/(np.exp(VD/kT)-1)
    g=gx(Th,D) if Th>0 else 0.0
    Ea12=phi-kT*g+drain
    return dict(shape=shape,phi=phi,dpsi=dpsi,lam=lam,ms=ms,tw=tw,Tbar=Tbar,Theta=Th,D=D,ThD=Th**2/D,g=g,
                Ea_qm=Eaq,Ea_wkb=Eaw,Ea_eq12=Ea12,top=top)
if __name__=="__main__":
    which=sys.argv[1] if len(sys.argv)>1 else 'main'
    if which=='main':
        grid=list(itertools.product(['exp'],[0.1,0.3,0.6,1.0],[0.05,0.2,0.5,0.8],[1,3,10,30,100],[0.05,0.12,0.26,0.5],['cryo','low','mid','high']))
    elif which=='shapes':
        grid=list(itertools.product(['tri','par'],[0.3,0.6,1.0],[0.05,0.2,0.5,0.8],[1,3,10,30],[0.12,0.5],['cryo','mid']))
    elif which=='IF':
        grid=list(itertools.product(['expIF'],[0.3,0.6,1.0],[0.0001,0.05,0.2,0.5,0.8],[1.5,3,6,15,40],[0.12],['mid']))
    with Pool(4) as p: rows=p.map(one,grid,chunksize=4)
    json.dump(rows,open(f'sweep_{which}.json','w'))
    print(which,len(rows),'cases done')
