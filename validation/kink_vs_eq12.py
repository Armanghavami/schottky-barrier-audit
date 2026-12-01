# kink_vs_eq12.py (30 Nov 2026): the published-procedure readings of Table E1 (ambi_map.json, two carriers, kink criterion)
# against Eq. (12) in exact-WKB form evaluated at the band bending of the kink, dpsi = alpha*V_k (V_FB = 0).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import json, numpy as np, sys
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from gexact import g
hbar=1.054571817e-34; m0=9.1093837e-31; q=1.602176634e-19; kB=8.617333e-5
T=345.; kT=kB*T; ell=hbar/np.sqrt(8*0.12*m0*kT*q)*1e9
out=[]
for d in json.load(open(os.path.join(HERE,'ambi_map.json'))):
    dpsi=d['alpha']*d['Vk']; Th=ell*dpsi/(kT*d['lam']); D=dpsi/kT
    pred=d['phin']-kT*g(Th,D) if dpsi>0 else d['phin']
    out.append(dict(phin=d['phin'],lam=d['lam'],Vk=d['Vk'],dpsi=dpsi,Theta=Th,ThD=Th**2/D,reading=d['Ek'],pred=pred,diff=d['Ek']-pred))
    print(f"phin {d['phin']:.2f} lam {d['lam']:4.1f} Vk {d['Vk']:.1f} dpsi {dpsi:.3f} Theta {Th:5.2f} Th2/D {Th**2/D:5.2f} reading {d['Ek']:.3f} Eq12 {pred:.3f} diff {d['Ek']-pred:+.3f}")
e=np.array([o['diff'] for o in out]); print('all 20: max |diff| %.3f median %.3f'%(abs(e).max(),np.median(abs(e))))
json.dump(out,open('kink_vs_eq12.json','w'),indent=1)
