# niu_sens.py: sensitivity of the forward prediction for Niu 2025 (2D Te, TiOx gate EOT 0.88 nm) to the unknowns.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,HERE)
from forward_wires import Ea_curve, kink
Eg=0.35; phip=0.0217; phin=Eg-phip; obs=Eg-(0.0387+0.0217)
out=[]
for m,ex,tb,eot in [(0.1,23,6,0.88),(0.2,23,6,0.88),(0.1,15,6,0.88),(0.1,30,6,0.88),(0.1,23,4,0.88),(0.1,23,10,0.88),(0.1,23,6,2.0),(0.2,15,4,0.88)]:
    lam=float(np.sqrt(ex*tb*eot/3.9)); alpha=0.13; psis=np.arange(-0.45,Eg+0.45+1e-9,0.01); VGs=np.sort((phin-psis)/alpha)
    Ea=Ea_curve(phin,Eg,alpha,lam,m,m,VGs); vkn,ekn,_=kink(VGs,Ea); vkp,ekp,_=kink(-VGs[::-1],Ea[::-1])
    r=dict(m=m,eps_x=ex,tb=tb,eot=eot,lam=round(lam,2),pred_n=ekn,pred_p=ekp,pred_short=None if None in (ekn,ekp) else Eg-ekn-ekp,obs_short=obs)
    out.append(r); print(json.dumps({k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()}),flush=True)
json.dump(out,open(os.path.join(HERE,'niu_sens.json'),'w'),indent=1)
