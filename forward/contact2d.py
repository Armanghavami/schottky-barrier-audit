# contact2d.py (30 Nov 2026): the rule for 2D-material transistors with TOP contacts on a back gate.
# Planar (x,z) self-consistent Poisson-Boltzmann: back gate at z=-tox, oxide, flake 0<z<tb (anisotropic eps_x, eps_z,
# mobile electrons and holes, Boltzmann, E_F=0), air above; metal on top of the flake for x<=0 (Ec = phi_n at the
# interface). Gate given as Ug = the channel band far from the contact without charge (eV), so traps/gate efficiency
# only rescale the gate axis. Transport: "L-path" WKB: from the metal interface at x<=0 vertically (mass mz) to the
# lowest band in that column, then along the lowest band of the flake (mass mx) to the channel; Landauer supply,
# summed over the contact, read as ln(I/T) over 295-400 K like everything else in the paper. Both carriers.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla, json, sys, time
kB=8.617333e-5; QE=18.095; hbar=1.054571817e-34; m0=9.1093837e-31; q=1.602176634e-19
CK=2*m0*q/hbar**2*1e-18          # kappa^2 [nm^-2] = CK*m*(U-E)[eV]
Ts=np.array([295,320,340,360,380,400.]); VD=0.1
f=lambda e,kT:1/(1+np.exp(np.clip(e/kT,-200,200)))
def seg(a,b,h): n=max(1,int(np.ceil((b-a)/h))); return np.linspace(a,b,n+1)
def axis(parts): return np.unique(np.round(np.concatenate([seg(*p) for p in parts]),6))
def build(tb=6.0,tox=285.0,eps_x=13.0,eps_z=8.0,eps_ox=3.9,Lc=400.0,X=1500.0,H=400.0):
    x=axis([(-Lc,-60,8),(-60,-12,1.5),(-12,12,0.3),(12,60,1.5),(60,250,5),(250,800,15),(800,X,40)])
    hz_ox=min(10.0,tox/8)
    z=axis([(-tox,-25,hz_ox),(-25,-3,1.0),(-3,0,0.25),(0,tb,min(0.2,tb/10)),(tb,tb+3,0.25),(tb+3,tb+30,1.5),(tb+30,tb+H,12)])
    nx,nz=len(x),len(z); X2,Z2=np.meshgrid(x,z,indexing='ij')
    flake=(Z2>=-1e-9)&(Z2<=tb+1e-9); ox=Z2<0
    ex=np.where(flake,eps_x,np.where(ox,eps_ox,1.0)); ez=np.where(flake,eps_z,np.where(ox,eps_ox,1.0))
    metal=(X2<=1e-9)&(Z2>=tb-1e-9); gate=np.isclose(Z2,-tox); fixed=metal|gate; free=~fixed
    idx=-np.ones((nx,nz),int); idx[free]=np.arange(free.sum()); N=int(free.sum())
    hx=np.gradient(x)*0+0; hx[1:-1]=(x[2:]-x[:-2])/2; hx[0]=(x[1]-x[0])/2; hx[-1]=(x[-1]-x[-2])/2
    hz=np.zeros(nz); hz[1:-1]=(z[2:]-z[:-2])/2; hz[0]=(z[1]-z[0])/2; hz[-1]=(z[-1]-z[-2])/2
    hm=lambda a,c:2*a*c/(a+c)
    rows=[];cols=[];data=[];brow=[];bcol=[];bdat=[]
    I,J=np.nonzero(free)
    for i,j in zip(I,J):
        k=idx[i,j]; diag=0.0; nb=[]
        if i+1<nx: nb.append((i+1,j,hm(ex[i,j],ex[i+1,j])*hz[j]/(x[i+1]-x[i])))
        if i-1>=0: nb.append((i-1,j,hm(ex[i,j],ex[i-1,j])*hz[j]/(x[i]-x[i-1])))
        if j+1<nz: nb.append((i,j+1,hm(ez[i,j],ez[i,j+1])*hx[i]/(z[j+1]-z[j])))
        if j-1>=0: nb.append((i,j-1,hm(ez[i,j],ez[i,j-1])*hx[i]/(z[j]-z[j-1])))
        for ii,jj,w in nb:
            diag-=w
            if fixed[ii,jj]: brow.append(k); bcol.append(ii*nz+jj); bdat.append(w)
            else: rows.append(k); cols.append(idx[ii,jj]); data.append(w)
        rows.append(k); cols.append(k); data.append(diag)
    A=sp.csr_matrix((data,(rows,cols)),shape=(N,N)).tocsc(); B=sp.csr_matrix((bdat,(brow,bcol)),shape=(N,nx*nz))
    # charge weight = cell area inside the flake (half cells on the flake faces)
    wz=np.zeros(nz)
    for j in range(nz):
        if -1e-9<=z[j]<=tb+1e-9:
            lo=max(0.0,z[j]-(z[j]-z[j-1])/2 if j>0 else z[j]); hi=min(tb,z[j]+(z[j+1]-z[j])/2 if j<nz-1 else z[j]); wz[j]=max(hi-lo,0)
    W=(hx[:,None]*wz[None,:])[free]
    jf=np.where((z>=-1e-9)&(z<=tb+1e-9))[0]
    return dict(x=x,z=z,nx=nx,nz=nz,A=A,B=B,free=free,metal=metal,gate=gate,W=W,jf=jf,hx=hx,tb=tb,tox=tox)
def solve(G,phin,Ug,T,Eg,Nc,Nv,U0=None,charge=True):
    kT=kB*T; val=np.zeros((G['nx'],G['nz'])); val[G['metal']]=phin; val[G['gate']]=Ug
    b=-(G['B']@val.ravel()); A=G['A']; W=G['W']; on=W>0
    U=spla.spsolve(A,b) if U0 is None else U0.copy()
    if charge:
        nc=Nc*1e-21*(T/300)**1.5; nv=Nv*1e-21*(T/300)**1.5
        for it in range(300):
            n=nc*np.exp(np.clip(-U/kT,-300,80)); p=nv*np.exp(np.clip(-(Eg-U)/kT,-300,80))
            F=A@U-b-QE*W*(p-n)
            Jm=A-sp.diags(QE*W*(n+p)/kT)
            dU=spla.spsolve(Jm.tocsc(),-F); U+=np.clip(dU,-0.1,0.1)
            if np.abs(dU).max()<1e-7: break
    full=val.copy(); full[G['free']]=U
    return full,U
def lpath_current(G,full,phin_c,Eg,T,carrier,mx,mz,nE=900):
    """phin_c: barrier of this carrier at the metal. Works in the carrier's own energy: e = U (electrons) or Eg-U (holes)."""
    x,z=G['x'],G['z']; jf=G['jf']; kT=kB*T
    P=full[:,jf] if carrier=='n' else Eg-full[:,jf]           # carrier band, (nx, nflake), last column = metal interface
    zz=z[jf]; dz=np.diff(zz)
    V=P.min(1); jv=P.argmin(1)                               # valley (lowest band of each column)
    Vend=V[-1]
    if Vend>phin_c+30*kT: return 1e-300
    E=np.linspace(Vend+1e-4,max(phin_c,V.max())+40*kT,nE)
    dx=np.diff(x); Vm=0.5*(V[1:]+V[:-1])
    kx=np.sqrt(np.clip(CK*mx*(Vm[None,:]-E[:,None]),0,None))*dx[None,:]      # (nE, nx-1)
    Sl=np.concatenate([np.cumsum(kx[:,::-1],1)[:,::-1],np.zeros((nE,1))],1)    # action from x_i to the far end
    ic=np.where(x<=1e-9)[0]; I_E=np.zeros(nE)
    for i in ic:
        col=P[i]; seg=slice(jv[i],len(zz)); cm=0.5*(col[seg][1:]+col[seg][:-1]); d=dz[jv[i]:]
        Sv=(np.sqrt(np.clip(CK*mz*(cm[None,:]-E[:,None]),0,None))*d[None,:]).sum(1)
        I_E+=G['hx'][i]*np.exp(-2*(Sv+Sl[:,i]))
    return float(np.trapezoid(I_E*(f(E,kT)-f(E+VD,kT)),E))
def readings(G,phin,Ug,Eg,Nc,Nv,mxn,mzn,mxp,mzp,U0s=None,charge=True):
    yn=[];yp=[];yt=[];Us=[];chan=[]
    for k,T in enumerate(Ts):
        full,U=solve(G,phin,Ug,T,Eg,Nc,Nv,None if U0s is None else U0s[k],charge); Us.append(U)
        In=lpath_current(G,full,phin,Eg,T,'n',mxn,mzn); Ip=lpath_current(G,full,Eg-phin,Eg,T,'p',mxp,mzp)
        yn.append(np.log(In/T)); yp.append(np.log(Ip/T)); yt.append(np.log((In+Ip)/T)); chan.append(float(full[-1,G['jf']].min()))
    x=1/(kB*Ts); s=lambda y:float(-np.polyfit(x,np.array(y),1)[0])
    return s(yt),s(yn),s(yp),Us,chan
if __name__=='__main__':
    cfg=json.loads(sys.argv[1]); out_name=sys.argv[2]
    p=dict(tb=6.0,tox=285.0,eps_x=13.0,eps_z=8.0,eps_ox=3.9,Eg=1.0,phin=0.55,Nc=2e19,Nv=2e19,mxn=0.5,mzn=1.0,mxp=0.6,mzp=1.0,
           Ug_lo=-0.45,Ug_hi=1.45,step=0.013,charge=True); p.update(cfg)
    G=build(p['tb'],p['tox'],p['eps_x'],p['eps_z'],p['eps_ox']); print('nodes',G['A'].shape[0],flush=True)
    Ugs=np.round(np.arange(p['Ug_hi'],p['Ug_lo']-1e-9,-p['step']),4)   # descending Ug = increasing gate voltage
    res=[]; U0s=None; t0=time.time()
    for ug in Ugs:
        Et,En,Ep,U0s,chan=readings(G,p['phin'],ug,p['Eg'],p['Nc'],p['Nv'],p['mxn'],p['mzn'],p['mxp'],p['mzp'],U0s,p['charge'])
        res.append(dict(Ug=float(ug),Ea=Et,Ea_n=En,Ea_p=Ep,chan_band=chan[0]))
        print(f"Ug {ug:+.3f} Ea {Et:.3f} (n {En:.3f} p {Ep:.3f}) chan {chan[0]:+.3f}  {time.time()-t0:.0f}s",flush=True)
    json.dump(dict(params=p,res=res),open(out_name,'w'),indent=1)
