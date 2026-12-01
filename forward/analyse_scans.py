# analyse_scans.py: apply the published kink procedure (v7/ambi.kink) to the 2D top-contact scans, both carriers,
# and test the barrier sum. Gate axis: VG := -Ug/0.13 (so 0.013 eV steps = 0.1 V steps at alpha 0.13, as in Table E1).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import json, glob, sys, numpy as np
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from ambi import kink
rows=[]
for fn in sorted([f for f in glob.glob(os.path.join(HERE,'scan_*.json')) if 'summary' not in f]):
    d=json.load(open(fn)); p=d['params']; r=d['res']
    Ug=np.array([a['Ug'] for a in r]); Ea=np.array([a['Ea'] for a in r]); En=np.array([a['Ea_n'] for a in r]); Ep=np.array([a['Ea_p'] for a in r])
    VG=-Ug/0.13
    o=np.argsort(VG); VG,Ea,En,Ep,Ug=VG[o],Ea[o],En[o],Ep[o],Ug[o]
    vkn,ekn,sln=kink(VG,Ea)                     # electron kink (gate increasing)
    vkp,ekp,slp=kink(-VG[::-1],Ea[::-1])        # hole kink (gate decreasing)
    phin=p['phin']; phip=p['Eg']-phin
    fb=int(np.argmin(abs(Ug-phin)))
    row=dict(file=fn.split('/')[-1],tb=p['tb'],tox=p['tox'],eps_ox=p['eps_ox'],phin=phin,phip=phip,Eg=p['Eg'],
             Ea_max=float(Ea.max()),Ug_at_max=float(Ug[np.argmax(Ea)]),Ea_at_true_FB=float(Ea[fb]),
             kink_n_Ug=None if vkn is None else float(-vkn*0.13),read_n=ekn,trend_n_over_alpha=sln/0.13,
             kink_p_Ug=None if vkp is None else float(vkp*0.13),read_p=ekp,trend_p_over_alpha=slp/0.13)
    if ekn is not None and ekp is not None:
        s=ekn+ekp; row.update(sum=s,delta=s-p['Eg'],verdict='pass' if abs(s-p['Eg'])<=0.1 else ('borderline' if abs(s-p['Eg'])<=0.2 else ('fail short' if s<p['Eg'] else 'fail over')))
    rows.append(row); print(json.dumps({k:(round(v,3) if isinstance(v,float) else v) for k,v in row.items()}))
json.dump(rows,open(os.path.join(HERE,'scan_summary.json'),'w'),indent=1)
