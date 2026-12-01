# validate_eq12.py (30 Nov 2026): reviewer check. Full model (exact WKB through the exponential spike, Eq. 9, Landauer
# with Fermi factors, V_D = 0.1 V, one carrier) at FIXED band bending dpsi: Arrhenius reading from ln(I/T), 295-400 K.
# Compare the deficit phi - Ea with (a) the mode kT*Theta^2 (old Eq. 12) and (b) the mean kT*g(Theta) (triangular top).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from model import kB,q,h,trans
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from mean_depth import g as gfun
hbar=1.054571817e-34; m0=9.1093837e-31
Ts=np.array([295,320,340,360,380,400.]); ME=0.12; VD=0.1; phi=0.55
f=lambda e,kT:1/(1+np.exp(np.clip(e/kT,-200,200)))
def ell(T,m=ME): return hbar/np.sqrt(8*m*m0*kB*T*q)*1e9
def reading(dpsi,lam):
    psi=phi-dpsi; y=[]
    for T in Ts:
        kT=kB*T; E=np.linspace(psi-0.05,phi+45*kT,6000)
        I=np.trapezoid(trans(E,phi,psi,lam,ME)*(f(E,kT)-f(E+VD,kT)),E); y.append(np.log(I/T))
    return -np.polyfit(1/(kB*Ts),np.array(y),1)[0]
Tm=345.; kTm=kB*Tm; rows=[]
for lam in [1.5,3,6,15,40]:
    for dpsi in [0.01,0.02,0.04,0.06,0.1,0.15,0.2,0.3]:
        Th=ell(Tm)*dpsi/(kTm*lam)
        if Th>6: continue
        Ea=reading(dpsi,lam); d=phi-Ea; gg=gfun(Th)[0] if Th>0.05 else 0.0
        rows.append(dict(lam=lam,dpsi=dpsi,Theta=Th,deficit=d,mode=kTm*Th**2,mean=kTm*gg))
        print(f"lam {lam:4.1f} dpsi {dpsi:.2f} Theta {Th:5.2f}  deficit {d*1000:6.1f} meV  mode kT*Th^2 {kTm*Th**2*1000:6.1f}  mean kT*g {kTm*gg*1000:6.1f}  (mean-deficit {1000*(kTm*gg-d):+5.1f})",flush=True)
json.dump(rows,open('validate_eq12.json','w'),indent=1)
