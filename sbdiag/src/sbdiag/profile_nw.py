#!/usr/bin/env python3
"""profile_nw.py: spike profile of a gate-all-around nanowire Schottky junction for sbdiag.py's general-profile mode.

Solves the axisymmetric electrostatics of metal lead / nanowire / gate oxide / surrounding gate, either charge-free
(Laplace; valid in subthreshold) or self-consistently with mobile electrons and holes (Poisson-Boltzmann), and writes
u(z) = (phi_n - Ec(z)) / (phi_n - Ec(far)) on the axis and at the surface, as JSON that sbdiag.py reads under "profile".

Usage: python3 profile_nw.py --d 35 --tox 13.5 --eps_s 16 --eps_ox 9 --gate_edge 0 [--phi_n 0.57 --dpsi 0.45 --T 345
       --Eg 0.646 --Nc 1.28e19 --Nv 7.4e18] [--charge] > profile.json
Energies in eV relative to the metal Fermi level; lengths in nm; densities in cm^-3 at T.
"""
import argparse, json, sys
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla
QE=18.095; kB=8.617333e-5
def build(R,tox,eps_s,eps_ox,zg,zmin=-40.0,zmax=200.0,h=0.25):
    rmax=R+tox; nr=int(round(rmax/h))+1; nz=int(round((zmax-zmin)/h))+1
    r=np.linspace(0,rmax,nr); z=np.linspace(zmin,zmax,nz); Rg,Zg=np.meshgrid(r,z,indexing='ij')
    eps=np.where(Rg<=R+1e-9,eps_s,eps_ox); metal=(Zg<=0)&(Rg<=R+1e-9); gate=(np.isclose(Rg,rmax))&(Zg>=zg)
    fixed=metal|gate; free=~fixed; idx=-np.ones((nr,nz),int); idx[free]=np.arange(free.sum()); N=int(free.sum())
    rows=[];cols=[];data=[];br=[];bc=[];bd=[]; hm=lambda a,c:2*a*c/(a+c)
    for i,j in zip(*np.nonzero(free)):
        k=idx[i,j]; diag=0.0; nb=[]
        if i==0: nb.append((1,j,4*hm(eps[0,j],eps[1,j])/h**2))
        else:
            if i<nr-1: nb.append((i+1,j,hm(eps[i,j],eps[i+1,j])*(r[i]+h/2)/(r[i]*h**2)))
            nb.append((i-1,j,hm(eps[i,j],eps[i-1,j])*(r[i]-h/2)/(r[i]*h**2)))
        for jj in (j-1,j+1):
            if 0<=jj<nz: nb.append((i,jj,0.5*(eps[i,j]+eps[i,jj])/h**2))
        for ii,jj,w in nb:
            diag-=w
            if fixed[ii,jj]: br.append(k); bc.append(ii*nz+jj); bd.append(w)
            else: rows.append(k); cols.append(idx[ii,jj]); data.append(w)
        rows.append(k); cols.append(k); data.append(diag)
    return dict(r=r,z=z,A=sp.csr_matrix((data,(rows,cols)),shape=(N,N)),B=sp.csr_matrix((bd,(br,bc)),shape=(N,nr*nz)),
                free=free,metal=metal,gate=gate,semi=((Rg<=R+1e-9)&(Zg>0))[free],R=R,nr=nr,nz=nz)
def solve(G,phin,Ug,T,Eg,Nc,Nv,charge):
    kT=kB*T; val=np.zeros((G['nr'],G['nz'])); val[G['metal']]=phin; val[G['gate']]=Ug
    b=-(G['B']@val.ravel()); U=spla.spsolve(G['A'].tocsc(),b); s=G['semi']
    if charge:
        nc=Nc*1e-21; nv=Nv*1e-21
        for _ in range(200):
            n=nc*np.exp(np.clip(-U/kT,-300,60)); p=nv*np.exp(np.clip(-(Eg-U)/kT,-300,60))
            F=G['A']@U-b-QE*np.where(s,p-n,0.0); J=G['A']-sp.diags(np.where(s,QE*(n+p)/kT,0.0))
            dU=spla.spsolve(J.tocsc(),-F); U+=np.clip(dU,-0.05,0.05)
            if np.abs(dU).max()<1e-8: break
    full=val.copy(); full[G['free']]=U; return full
def main(argv=None):
    a=argparse.ArgumentParser(prog="sbdiag-profile-nw")
    for k,v in dict(d=35.0,tox=13.5,eps_s=16.0,eps_ox=9.0,gate_edge=0.0,phi_n=0.57,dpsi=0.45,T=345.0,Eg=0.646,Nc=1.28e19,Nv=7.4e18).items():
        a.add_argument('--'+k,type=float,default=v)
    a.add_argument('--charge',action='store_true'); o=a.parse_args(argv)
    G=build(o.d/2,o.tox,o.eps_s,o.eps_ox,o.gate_edge)
    full=solve(G,o.phi_n,o.phi_n-o.dpsi,o.T,o.Eg,o.Nc,o.Nv,o.charge)
    z=G['z']; j0=int(np.argmin(abs(z))); iR=int(np.argmin(abs(G['r']-o.d/2)))
    out={}
    for name,i in (('axis',0),('surface',iR)):
        Ec=full[i,j0:]; dps=o.phi_n-Ec[-1]; out[name]=dict(z_nm=[round(float(x),3) for x in z[j0:][::2]],
            u=[round(float(x),5) for x in ((o.phi_n-Ec)/dps)[::2]],dpsi_actual=round(float(dps),4))
    rr=G['r'][G['r']<=o.d/2+1e-9]; sel=np.linspace(0,len(rr)-1,10).round().astype(int)
    edges=np.concatenate([[0],0.5*(rr[sel][1:]+rr[sel][:-1]),[o.d/2]]); wts=np.pi*(edges[1:]**2-edges[:-1]**2)
    Ecf=full[sel,j0:]; dps=o.phi_n-Ecf[0,-1]
    out['wire']=dict(z_nm=[round(float(x),3) for x in z[j0:][::2]],u=[[round(float(x),5) for x in ((o.phi_n-e)/dps)[::2]] for e in Ecf],
                     weights=[round(float(x),3) for x in wts],radii_nm=[round(float(x),3) for x in rr[sel]],dpsi_actual=round(float(dps),4))
    out['note']=('self-consistent with mobile charge' if o.charge else 'charge-free (Laplace)')+f", d {o.d} nm, tox {o.tox} nm"
    json.dump(out,sys.stdout)
    return 0
if __name__=="__main__":
    sys.exit(main())
