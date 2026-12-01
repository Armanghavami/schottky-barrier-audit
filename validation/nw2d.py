# nw2d.py (30 Nov 2026): axisymmetric electrostatics of a metal-lead / gated-nanowire junction (no free charge,
# subthreshold). Solves div(eps grad u) = 0 for the band bending u(r,z) (Ec = phi_n - u), with u = 0 on the metal
# lead (z<=0, r<=R), u = 1 on a surrounding gate at r = R + tox for z >= zg, zero normal field elsewhere on the
# boundary. u scales linearly with the far-field band bending dpsi (Laplace, no charge).
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla
def solve(R=17.5,tox=13.5,eps_s=16.0,eps_ox=9.0,zg=0.0,zmin=-40.0,zmax=200.0,h=0.25):
    rmax=R+tox; nr=int(round(rmax/h))+1; nz=int(round((zmax-zmin)/h))+1
    r=np.linspace(0,rmax,nr); z=np.linspace(zmin,zmax,nz)
    Rg,Zg=np.meshgrid(r,z,indexing='ij')
    eps=np.where(Rg<=R+1e-9,eps_s,eps_ox)
    metal=(Zg<=0)&(Rg<=R+1e-9)
    gate=(np.isclose(Rg,rmax))&(Zg>=zg)
    fixed=metal|gate; val=np.where(gate,1.0,0.0)
    idx=-np.ones((nr,nz),int); free=~fixed; idx[free]=np.arange(free.sum()); N=int(free.sum())
    rows=[];cols=[];data=[]; b=np.zeros(N)
    hm=lambda a,c: 2*a*c/(a+c)
    I,J=np.nonzero(free)
    for i,j in zip(I,J):
        k=idx[i,j]; diag=0.0; nb=[]
        if i==0:
            w=4*hm(eps[0,j],eps[1,j])/h**2; nb.append((1,j,w))
        else:
            if i<nr-1:
                rp=r[i]+h/2; w=hm(eps[i,j],eps[i+1,j])*rp/(r[i]*h**2); nb.append((i+1,j,w))
            rmn=r[i]-h/2; w=hm(eps[i,j],eps[i-1,j])*rmn/(r[i]*h**2); nb.append((i-1,j,w))
        for jj in (j-1,j+1):
            if 0<=jj<nz: nb.append((i,jj,0.5*(eps[i,j]+eps[i,jj])/h**2))
        for ii,jj,w in nb:
            diag-=w
            if fixed[ii,jj]: b[k]-=w*val[ii,jj]
            else: rows.append(k); cols.append(idx[ii,jj]); data.append(w)
        rows.append(k); cols.append(k); data.append(diag)
    A=sp.csr_matrix((data,(rows,cols)),shape=(N,N))
    u=val.copy(); u[free]=spla.spsolve(A.tocsc(),b)
    return r,z,u
if __name__=="__main__":
    import time; t=time.time()
    r,z,u=solve(zg=0.0)
    print('solved %.1fs'%(time.time()-t), u.shape)
    j0=np.argmin(abs(z-0)); 
    for rr in [0,8,14,17,17.25]:
        i=np.argmin(abs(r-rr)); prof=u[i,j0:]; zz=z[j0:]
        # distance to reach 1-1/e of far value
        z63=zz[np.argmax(prof>=1-np.exp(-1))]; z10=zz[np.argmax(prof>=0.1)]
        slope0=(prof[1]-prof[0])/(zz[1]-zz[0])
        print(f"r {r[i]:5.2f}: u(z=1nm) {np.interp(1,zz,prof):.3f} u(5) {np.interp(5,zz,prof):.3f} u(15) {np.interp(15,zz,prof):.3f}  z(63%) {z63:.1f} nm  1/slope at top {1/slope0:.1f} nm")
