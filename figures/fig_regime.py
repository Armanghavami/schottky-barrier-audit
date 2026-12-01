# fig_regime.py (30 Nov 2026): regime map of Eq. (12) and the universality test against exact QM.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import json, numpy as np, sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from gexact import g as gx
from mean_depth import g as gtri
kB=8.617333e-5
Th=np.logspace(-2,1.5,90); R=np.logspace(-3,2,90)
G=np.zeros((len(R),len(Th))); FR=np.zeros_like(G)
for i,r in enumerate(R):
    for j,t in enumerate(Th):
        D=t**2/r; gg=gx(t,D); G[i,j]=gg; FR[i,j]=gg/D
fig,ax=plt.subplots(1,3,figsize=(15,4.6))
a=ax[0]
reg=np.where(G<1,0,np.where(FR<0.5,1,2))
cm=matplotlib.colors.ListedColormap(['#dbe9f6','#fde2b5','#f6c1c1'])
a.pcolormesh(Th,R,reg,cmap=cm,shading='auto')
cs=a.contour(Th,R,G,levels=[1,3,10,30],colors='k',linewidths=0.7); a.clabel(cs,fmt=lambda v:f'g={v:g}',fontsize=7)
a.axhline(0.03,color='#555',ls='--',lw=0.8); a.text(0.012,0.035,'above: shape of the spike matters',fontsize=7,color='#333')
a.set_xscale('log'); a.set_yscale('log'); a.set_xlabel('Θ = ℓΔψ/(kTλ)'); a.set_ylabel('Θ²/D = kTΘ²/Δψ')
a.text(0.02,0.002,'thermionic\nδ < kT',fontsize=9); a.text(1.2,0.002,'thermionic-field\nδ < Δψ/2',fontsize=9); a.text(3,10,'strong tunnelling\nreading follows ψ',fontsize=9)
# published Al/Ge kink points (devices 1,3,4; alpha 0.131) for lam 3 and 15 nm
ell=1.634; kT=kB*345
for lam,mk in [(3,'o'),(15,'s')]:
    for dv in [0.485,0.432,0.288]:
        t=ell*dv/(kT*lam); D=dv/kT; a.plot(t,t**2/D,mk,mfc='none',mec='k',ms=6)
a.set_title('a  Regimes of Eq. (12), exponential spike',fontsize=10,loc='left')
# universality: error of Eq. (12) against exact QM, in units of kT
b=ax[1]; M=json.load(open(os.path.join(HERE,'..','validation','sweep_main.json')))
cols={'cryo':'#3b6fb6','low':'#59a14f','mid':'#e8a33d','high':'#c8553d'}
for tw in cols:
    rr=[r for r in M if r['tw']==tw]
    x=[max(r['g'],1e-2) for r in rr]; y=[(r['Ea_eq12']-r['Ea_qm'])/(kB*r['Tbar']) for r in rr]
    b.scatter(x,y,s=6,c=cols[tw],label={'cryo':'80–160 K','low':'200–300 K','mid':'295–400 K','high':'400–500 K'}[tw],alpha=0.7,lw=0)
b.axhline(0,color='k',lw=0.6); b.axhline(1,color='#777',ls=':',lw=0.8); b.axhline(-1,color='#777',ls=':',lw=0.8)
b.set_xscale('log'); b.set_xlabel('g(Θ, D) from Eq. (12)  (deficit / kT)'); b.set_ylabel('Eq. (12) minus exact quantum reading (kT)')
b.legend(fontsize=7,frameon=False,loc='upper left',ncol=2)
b.set_title('b  1280 cases: φ 0.1–1 eV, λ 1–100 nm, m* 0.05–0.5',fontsize=10,loc='left')
# shapes
c=ax[2]; S=json.load(open(os.path.join(HERE,'..','validation','sweep_shapes.json')))
for sh,colr in [('tri','#7b4ea3'),('par','#2a9d8f')]:
    rr=[r for r in S if r['shape']==sh]
    c.scatter([r['ThD'] for r in rr],[1000*(r['Ea_eq12']-r['Ea_qm']) for r in rr],s=8,c=colr,label={'tri':'triangular, Eq. (12)','par':'parabolic, Eq. (12)'}[sh],alpha=0.7,lw=0)
    c.scatter([r['ThD'] for r in rr],[1000*(r['Ea_wkb']-r['Ea_qm']) for r in rr],s=8,marker='x',c=colr,label={'tri':'triangular, general form','par':'parabolic, general form'}[sh],alpha=0.7,lw=0.6)
c.set_xscale('log'); c.axhline(0,color='k',lw=0.6); c.set_xlabel('Θ²/D'); c.set_ylabel('error against exact quantum (meV)')
c.legend(fontsize=7,frameon=False); c.set_title('c  Other spike shapes',fontsize=10,loc='left')
plt.tight_layout(); import os; out=os.environ.get('FIGOUT',os.path.join(HERE,'fig_regime.png')); plt.savefig(out,dpi=160); print('saved')
