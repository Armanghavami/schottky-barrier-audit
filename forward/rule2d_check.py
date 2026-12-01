# rule2d_check.py: does the one-dimensional rule (exponential spike, exact WKB, both carriers, published kink procedure)
# with the planar natural length lam = sqrt(eps_x*tb*tox/eps_ox) reproduce the 2D top-contact Poisson-Boltzmann scans?
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,HERE)
from forward_wires import Ea_curve, kink
cases=[('scan_tb6_sio2_285_p075.json',6,285,3.9,0.5,0.6),('scan_tb6_sio2_90_p075.json',6,90,3.9,0.5,0.6),
       ('scan_tb6_hfo2_10_p075.json',6,10,20,0.5,0.6),('scan_tb2_hfo2_10_p075_light.json',2,10,20,0.25,0.25),
       ('scan_tb6_hfo2_3_p075_light.json',6,3,20,0.25,0.25),('scan_tb6_sio2_285_p075_light.json',6,285,3.9,0.25,0.25)]
summ={r['file']:r for r in json.load(open('scan_summary.json'))}
out=[]
for fn,tb,tox,eo,me,mh in cases:
    if fn not in summ: continue
    lam=float(np.sqrt(13*tb*tox/eo)); VGs=np.round(np.arange(-8,10.01,0.1),2)
    Ea=Ea_curve(0.75,1.0,0.13,lam,me,mh,VGs); vkn,ekn,_=kink(VGs,Ea); vkp,ekp,_=kink(-VGs[::-1],Ea[::-1])
    r=dict(file=fn,lam_planar=round(lam,1),rule_sum=None if None in (ekn,ekp) else round(ekn+ekp,3),scan_sum=round(summ[fn].get('sum',float('nan')),3),
           rule_n=ekn,scan_n=summ[fn]['read_n'],rule_p=ekp,scan_p=summ[fn]['read_p'])
    out.append(r); print(json.dumps({k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()}),flush=True)
json.dump(out,open('rule2d_check.json','w'),indent=1)
