# ambi_qm.py (30 Nov 2026): Table E1 redone with the EXACT Schrodinger transmission for both carriers (no WKB):
# ideal ambipolar Ge contact, phi_p = Eg(T) - phi_n, alpha 0.13 eV/V, V_FB 0, V_D 0.1 V, m_e 0.12, m_h 0.28,
# kink procedure of Appendix E; then compares the kink reading with Eq. (12) (+ drain factor) at the kink band bending.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
from multiprocessing import Pool
sys.path.insert(0,os.path.join(HERE,'..','validation')); sys.path.insert(0,os.path.join(HERE,'..','validation'))
sys.path.insert(0,os.path.join(HERE,'..','validation')); sys.path.insert(0,os.path.join(HERE,'..','validation'))
from qmt import T_of_E, kB
from model import Eg
from ambi import kink
from gexact import g as gx
hbar=1.054571817e-34; m0=9.1093837e-31; q=1.602176634e-19
Ts=np.array([295,320,340,360,380,400.]); VD=0.1; alpha=0.13
f=lambda e,kT:1/(1+np.exp(np.clip(e/kT,-200,200)))
def prof(top,ch,lam):
    d=top-ch; L=lam*np.log(max(abs(d),1e-6)/1e-5) if abs(d)>1e-5 else lam
    dx=min(lam/60,0.1); n=max(int(np.ceil(L/dx)),20); xe=np.linspace(0,L,n+1); xm=0.5*(xe[1:]+xe[:-1])
    V=ch+d*np.exp(-xm/lam); return np.append(xe,L),np.append(V,ch)
def carrier_I(top,ch,lam,m,kT):
    E=np.linspace(max(ch,min(top,ch))+1e-5,max(top,ch)+40*kB*400,1200)
    xe,V=prof(top,ch,lam); Tr=T_of_E(E,xe,V,m,1.0,11.7)
    return np.trapezoid(Tr*(f(E,kT)-f(E+VD,kT)),E)
def Ea_curve(args):
    phin,lam=args; VGs=np.round(np.arange(-3,7.01,0.1),2); x=1/(kB*Ts); Ea=[]
    # electron transmission does not depend on T (phi_n fixed); cache per VG
    for vg in VGs:
        psi=phin-alpha*vg
        En=np.linspace(max(psi,min(phin,psi))+1e-5,max(phin,psi)+40*kB*400,1200)
        xe,V=prof(phin,psi,lam); Tn=T_of_E(En,xe,V,0.12,1.0,11.7)
        y=[]
        for T in Ts:
            kT=kB*T; In=np.trapezoid(Tn*(f(En,kT)-f(En+VD,kT)),En)
            pp=Eg(T)-phin; psh=Eg(T)-psi
            Ip=carrier_I(pp,psh,lam,0.28,kT)
            y.append(np.log((In+Ip)/T))
        Ea.append(-np.polyfit(x,np.array(y),1)[0])
    Ea=np.array(Ea); vk,ek,sl=kink(VGs,Ea)
    kTm=kB*345; ell=hbar/np.sqrt(8*0.12*m0*kTm*q)*1e9
    pred=None
    if vk is not None:
        dpsi=alpha*vk; Th=ell*dpsi/(kTm*lam); D=dpsi/kTm; pred=phin-kTm*gx(Th,D)-VD/(np.exp(VD/kTm)-1)
    return dict(phin=phin,lam=lam,Vk=vk,reading_qm=ek,trend_over_alpha=sl/alpha,pred_eq12=pred,Ea=Ea.tolist(),VGs=VGs.tolist())
if __name__=="__main__":
    grid=[(p,l) for p in [0.3,0.45,0.55,0.6] for l in [1.5,3,6,15,40]]
    with Pool(4) as pool: res=pool.map(Ea_curve,grid,chunksize=1)
    old={(d['phin'],d['lam']):d for d in json.load(open(os.path.join(HERE,'ambi_map.json')))}
    for r in res:
        o=old[(r['phin'],r['lam'])]
        print(f"phin {r['phin']:.2f} lam {r['lam']:4.1f} | QM kink {r['Vk']} V reading {r['reading_qm']}  | WKB-model reading {o['Ek']:.3f} at {o['Vk']} V | Eq12 at QM kink {r['pred_eq12']} | trend/alpha {r['trend_over_alpha']:.2f}")
    json.dump(res,open('ambi_qm.json','w'))
