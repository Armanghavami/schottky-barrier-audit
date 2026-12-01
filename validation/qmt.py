# qmt.py (30 Nov 2026): exact 1D effective-mass transmission (no WKB) through an arbitrary conduction-band profile.
# Metal (x<0): flat band at -EFm below the Fermi level, mass mm. Semiconductor (x>=0): profile V(x) on a fine grid of
# piecewise-constant slices, mass ms; channel (x>L): flat at V(L). BenDaniel-Duke matching (psi, psi'/m continuous).
# Integrate backward from a pure outgoing wave in the channel (stable: picks the growing evanescent solution).
import numpy as np
hbar=1.054571817e-34; m0=9.1093837e-31; q=1.602176634e-19; kB=8.617333e-5
C=2*m0*q/hbar**2*1e-18   # k^2 [nm^-2] = C * m/m0 * E[eV]
def kvec(E,V,m):
    return np.sqrt((C*m*(E-V)).astype(complex))
def T_of_E(E,xedges,Vmid,ms,mm=1.0,EFm=11.7):
    E=np.asarray(E,float)
    VR=Vmid[-1]; kR0=np.real(kvec(E,VR,ms))
    psi=np.ones_like(E,dtype=complex); dps=1j*kR0.astype(complex)
    logscale=np.zeros_like(E)  # log of the factor by which psi was divided (transmitted amplitude becomes 1/scale)
    d=np.diff(xedges)
    for j in range(len(Vmid)-1,-1,-1):
        k=kvec(E,Vmid[j],ms); kd=k*d[j]
        c=np.cos(kd)
        small=np.abs(k)<1e-12
        s_over_k=np.where(small, d[j], np.sin(kd)/np.where(small,1,k))
        psi,dps=psi*c-dps*s_over_k, psi*k**2*s_over_k+dps*c
        if j%50==0:
            nrm=np.maximum(np.abs(psi),np.abs(dps)/np.maximum(np.abs(k),1e-3))
            nrm=np.maximum(nrm,1e-300)
            psi=psi/nrm; dps=dps/nrm; logscale+=np.log(nrm)
    km=np.real(kvec(E,-EFm,mm))
    A=0.5*(psi+dps*mm/ms/(1j*km))
    # transmitted amplitude (relative to current psi normalisation) = exp(-logscale)
    lnT=np.log(np.maximum(kR0,1e-300)/ms)-np.log(km/mm)-2*np.log(np.abs(A))-2*logscale
    T=np.where(kR0>1e-9,np.exp(lnT),0.0)
    return T
def exp_profile(phi,dpsi,lam,dx=None,tail=1e-5):
    """Ec(x)=psi+dpsi*exp(-x/lam), psi=phi-dpsi. Returns slice edges and midpoint potentials."""
    psi=phi-dpsi
    L=lam*np.log(max(dpsi,1e-6)/tail) if dpsi>tail else lam
    if dx is None: dx=min(lam/80,0.05)
    n=int(np.ceil(L/dx)); xe=np.linspace(0,L,n+1); xm=0.5*(xe[1:]+xe[:-1])
    V=psi+dpsi*np.exp(-xm/lam)
    V=np.append(V,psi)   # last slice = channel (zero-thickness reference)
    xe=np.append(xe,L)
    return xe,V
