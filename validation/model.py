import numpy as np
kB=8.617333e-5; q=1.602177e-19; h=6.62607e-34; hbar=h/2/np.pi; m0=9.109e-31
def Eg(T): return 0.7437-4.774e-4*T**2/(T+235.)   # Varshni, Ge
def trans(E, top_int, psi, lam_nm, m):
    """Exact WKB for Ec(x)=psi+D exp(-x/lam): 2*int k dx = 4 lam sqrt(2m)/hbar [sqrt(D-e)-sqrt(e) atan(sqrt((D-e)/e))]"""
    T=np.zeros_like(E); hi=max(top_int,psi); T[E>=hi]=1.0
    if top_int>psi:
        D=top_int-psi; e=np.clip(E-psi,1e-12,None); sel=(E>=psi)&(E<top_int)
        g=np.sqrt(np.clip(D-e,0,None))-np.sqrt(e)*np.arctan(np.sqrt(np.clip(D-e,0,None)/e))
        expo=4*lam_nm*1e-9*np.sqrt(2*m*m0*q)/hbar*g
        T[sel]=np.exp(-expo[sel])
    return T
def current(VG,T,phin=0.55,VFB=-0.1,alpha=0.137,lam=3.0,me=0.12,mh=0.28,M=1.0,VD=0.05,AL=0.0,EL=0.35,phip=None,pinned=True):
    kT=kB*T
    pn=phin if not pinned else (Eg(T)-(phip if phip is not None else 0.09))
    if phip is None: phip=0.09
    pp=Eg(T)-pn
    psi=pn-alpha*(VG-VFB)          # channel Ec - E_F
    E=np.linspace(min(psi,pn)-0.05,max(psi,pn)+40*kT,1500)
    Tn=trans(E,pn,psi,lam,me)
    f=lambda e:1/(1+np.exp(np.clip(e/kT,-200,200)))
    In=2*q*q/h*M*np.trapezoid(Tn*(f(E)-f(E+VD)),E)
    # holes: barrier pp at interface, channel E_F-Ev = Eg-psi
    psh=Eg(T)-psi
    Eh=np.linspace(min(psh,pp)-0.05,max(psh,pp)+40*kT,1500)
    Th=trans(Eh,pp,psh,lam,mh)
    Ip=2*q*q/h*M*np.trapezoid(Th*(f(Eh)-f(Eh+VD)),Eh)
    IL=AL*np.exp(-EL/kT)
    return In,Ip,IL
