# qm_vs_wkb.py (30 Nov 2026): independent check of Eq. (12). Exact Schrodinger transmission (qmt.py) vs the WKB model
# (v6/model.trans) for the exponential spike; one carrier, Landauer window, V_D = 0.1 V, ln(I/T) Arrhenius 295-400 K.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,os.path.join(HERE,'..','validation')); sys.path.insert(0,os.path.join(HERE,'..','validation'))
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from qmt import T_of_E, exp_profile, kB
from model import trans
from gexact import g as gx
hbar=1.054571817e-34; m0=9.1093837e-31; q=1.602176634e-19
Ts=np.array([295,320,340,360,380,400.]); VD=0.1
f=lambda e,kT:1/(1+np.exp(np.clip(e/kT,-200,200)))
def reading_from_T(E,T):
    y=[]
    for TT in Ts:
        kT=kB*TT; I=np.trapezoid(T*(f(E,kT)-f(E+VD,kT)),E); y.append(np.log(I/TT))
    return -np.polyfit(1/(kB*Ts),np.array(y),1)[0]
def case(phi,dpsi,lam,ms,mm=1.0,EFm=11.7,dx=None):
    psi=phi-dpsi; E=np.linspace(psi+1e-4,phi+0.5,1500)
    xe,V=exp_profile(phi,dpsi,lam,dx=dx)
    Tq=T_of_E(E,xe,V,ms,mm,EFm)
    Tw=trans(E,phi,psi,lam,ms)
    Eaq=reading_from_T(E,Tq); Eaw=reading_from_T(E,Tw)
    kT=kB*345; ell=hbar/np.sqrt(8*ms*m0*kT*q)*1e9; Th=ell*dpsi/(kT*lam); D=dpsi/kT
    return dict(phi=phi,dpsi=dpsi,lam=lam,ms=ms,mm=mm,Theta=Th,ThD=Th**2/D,Ea_qm=Eaq,Ea_wkb=Eaw,Ea_eq12=phi-kT*gx(Th,D) if Th>0 else phi)
if __name__=="__main__":
    # convergence check
    for dx in [0.05,0.02,0.01]:
        r=case(0.55,0.2,3,0.12,dx=dx); print('dx',dx,'Ea_qm %.4f'%r['Ea_qm'])
    rows=[]
    for lam in [1.5,3,6,15,40]:
        for dpsi in [0.0,0.02,0.06,0.1,0.2,0.3]:
            for mm,EFm in [(1.0,11.7),(0.12,3.0)]:
                r=case(0.55,dpsi,lam,0.12,mm,EFm); rows.append(r)
                print(f"lam {lam:4.1f} dpsi {dpsi:.2f} Th {r['Theta']:5.2f} Th2/D {r['ThD']:5.2f} metal m {mm:4.2f} | Ea QM {r['Ea_qm']:.4f}  WKB {r['Ea_wkb']:.4f}  Eq12 {r['Ea_eq12']:.4f} | QM-WKB {1000*(r['Ea_qm']-r['Ea_wkb']):+6.1f} meV",flush=True)
    json.dump(rows,open('qm_vs_wkb.json','w'),indent=1)
