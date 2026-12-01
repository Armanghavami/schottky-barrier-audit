# mean_depth.py (30 Nov 2026): reviewer check of Eq. (12). Triangular top, depth u = eps/kT below the top.
# Weight (correct sign): W(u) = exp(+u - (2/(3*Theta)) u^1.5) for u>=0 (tunnelling), exp(+u) for u<0 (over the top).
# Mode u* = Theta^2. Mean <u> over W. With ln(I/T) Arrhenius and a gamma=0 (Landauer, V_D >> kT) current,
# Ea = phi - kT*(<u>+1), so the deficit is delta/kT = g(Theta) = <u> + 1 (g -> 0 for pure thermionic emission).
import numpy as np, json
from scipy.integrate import quad
def g(Th):
    f_pos=lambda u: np.exp(u-(2/(3*Th))*u**1.5)
    # integrate in pieces around the mode for accuracy
    um=Th**2; hi=um+40*Th*np.sqrt(2)+50
    Zp=quad(f_pos,0,hi,limit=400,points=[um] if um<hi else None)[0]; Mp=quad(lambda u:u*f_pos(u),0,hi,limit=400,points=[um] if um<hi else None)[0]
    Zn=1.0; Mn=-1.0   # int_{-inf}^0 e^u = 1, int u e^u = -1
    mean=(Mp+Mn)/(Zp+Zn); var=quad(lambda u:(u-mean)**2*f_pos(u),0,hi,limit=400)[0]+quad(lambda u:(u-mean)**2*np.exp(u),-60,0)[0]
    return mean+1, np.sqrt(var/(Zp+Zn))
if __name__=="__main__":
    rows=[]
    for Th in [0.25,0.5,0.75,1.0,1.25,1.5,2.0,2.5,3.0,4.0,5.0]:
        gg,sd=g(Th); rows.append(dict(Theta=Th,g=gg,mode=Th**2,sd=sd))
        print(f"Theta {Th:4.2f}  mode Theta^2 {Th**2:6.3f}  deficit g=<u>+1 {gg:6.3f}  g-Theta^2 {gg-Th**2:+6.3f}  ratio {gg/Th**2:5.2f}  spread sd {sd:5.2f}")
    json.dump(rows,open('mean_depth.json','w'),indent=1)
