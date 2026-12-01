# validate_eq12b.py: full model (validate_eq12.json) vs exact-WKB mean g(Theta,D) and the triangular-top mean.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import json, numpy as np, sys
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from gexact import g as gx
from mean_depth import g as gt
kB=8.617333e-5; kT=kB*345.
rows=json.load(open('validate_eq12.json')); out=[]
for r in rows:
    D=r['dpsi']/kT; Th=r['Theta']
    ex=kT*gx(Th,D); tri=kT*gt(Th)[0] if Th>0.05 else 0.0
    r.update(exact=ex,tri=tri,D=D,ratio=Th**2/D); out.append(r)
    print(f"lam {r['lam']:4.1f} dpsi {r['dpsi']:.2f} Theta {Th:5.2f} Th^2/D {Th**2/D:5.2f} | model deficit {r['deficit']*1000:6.1f} | exact-WKB mean {ex*1000:6.1f} ({1000*(ex-r['deficit']):+5.1f}) | triangle {tri*1000:6.1f} | mode {r['mode']*1000:6.1f}")
json.dump(out,open('validate_eq12b.json','w'),indent=1)
e=np.array([1000*(r['exact']-r['deficit']) for r in out]); print('exact-WKB minus model: max |err| %.1f meV, median %.1f'%(abs(e).max(),np.median(abs(e))))
