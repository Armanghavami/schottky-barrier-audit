# gexact.py (30 Nov 2026): Eq. (12) in exact-WKB form for the exponential spike Ec(x) = psi + dpsi*exp(-x/lam).
# Depth u = eps/kT below the top, D = dpsi/kT (spike depth). WKB exponent = (2 D^1.5/Theta) h(u/D),
# h(t) = sqrt(t) - sqrt(1-t)*arcsin(sqrt(t))  (-> t^1.5/3 for small t: triangular top).
# Weight W(u) = exp(u - (2 D^1.5/Theta) h(u/D)) for 0 <= u <= D, exp(u) for u < 0 (over the top), 0 below the channel band.
# Deficit of the ln(I/T) reading: delta/kT = g(Theta, D) = 1 + <u>.
import numpy as np
from scipy.integrate import quad
def h(t): t=np.clip(t,0,1); return np.sqrt(t)-np.sqrt(1-t)*np.arcsin(np.sqrt(t))
def g(Th,D):
    if Th<=0: return 0.0
    c=2*D**1.5/Th
    lw=lambda u: u-c*h(u/D)
    # shift to avoid overflow: find max of log-weight on [0,D]
    us=np.linspace(0,D,4001); L=lw(us); Lm=max(L.max(),0.0)
    W=lambda u: np.exp(lw(u)-Lm)
    Zp=quad(W,0,D,limit=500,points=[us[np.argmax(L)]])[0]; Mp=quad(lambda u:u*W(u),0,D,limit=500,points=[us[np.argmax(L)]])[0]
    Zn=np.exp(-Lm); Mn=-np.exp(-Lm)
    return 1+(Mp+Mn)/(Zp+Zn)
