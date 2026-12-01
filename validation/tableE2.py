# Table E2: g(Theta, r) with r = Theta^2/D (exact WKB, exponential spike); delta = kT*g
import json, numpy as np
from gexact import g
from mean_depth import g as gtri
Ths=[0.25,0.5,1,2,4]; rs=[0.0,0.03,0.1,0.3,1,3]
out=[]
for Th in Ths:
    row=[]
    for r in rs:
        val = gtri(Th)[0] if r==0 else g(Th,Th**2/r)
        row.append(round(float(val),2))
    out.append({'Theta':Th,'g':row})
    print(Th, row, ' Th^2+1.5tanh(1.2Th)=%.2f'%(Th**2+1.5*np.tanh(1.2*Th)))
json.dump({'r':rs,'rows':out},open('tableE2.json','w'),indent=1)
