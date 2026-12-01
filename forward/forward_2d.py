# forward_2d.py: FORWARD test of the rule on the published 2D pairs that fail the sum, using only geometry.
# Hypothesis H: the smaller published reading is the true smaller barrier; the larger true barrier is Eg - smaller.
# Screening length: planar natural length lam = sqrt(eps_x*tb*tox/eps_ox) (checked against the 2D top-contact
# Poisson-Boltzmann scans in rule2d_check.json: the 1D rule with this length is within 0.1 eV and on the short side).
# Simulate the ambipolar device, apply the published kink procedure, predict the sum shortfall, compare with published.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,HERE)
from forward_wires import Ea_curve, kink
cases=[
 dict(name='Wang J. 2019 MoTe2 few-layer, Cr/Au, 300 nm SiO2',Eg=1.0,rn=0.1225,rp=0.2059,tb=5,tox=300,ex=13,eo=3.9,me=0.5,mh=0.6),
 dict(name='Wang J. 2019 MoTe2 1L, Pd/Au, 300 nm SiO2',Eg=1.1,rn=0.1111,rp=0.1664,tb=0.7,tox=300,ex=13,eo=3.9,me=0.5,mh=0.6),
 dict(name='Pradhan 2018 ReSe2 6.7 nm, Cr/Au, 285 nm SiO2',Eg=1.19,rn=0.016,rp=0.2,tb=6.7,tox=285,ex=13,eo=3.9,me=0.4,mh=0.5),
 dict(name='Kamalakar 2015 BP ~5 nm, TiO2/Co, 285 nm SiO2',Eg=0.45,rn=0.2,rp=0.05,tb=5,tox=285,ex=10,eo=3.9,me=0.15,mh=0.15),
 dict(name='Niu 2025 Te ~6 nm, NiTe_x, TiOx gate EOT 0.88 nm',Eg=0.35,rn=0.0387,rp=0.0217,tb=6,tox=0.88,ex=23,eo=3.9,me=0.1,mh=0.1),
]
if __name__=='__main__':
  out=[]
  for c in cases:
    lam=float(np.sqrt(c['ex']*c['tb']*c['tox']/c['eo']))
    if c['rp']<=c['rn']: phip=c['rp']; phin=c['Eg']-phip
    else: phin=c['rn']; phip=c['Eg']-phin
    alpha=0.13; psis=np.arange(-0.45,c['Eg']+0.45+1e-9,0.013); VGs=np.sort((phin-psis)/alpha)
    Ea=Ea_curve(phin,c['Eg'],alpha,lam,c['me'],c['mh'],VGs)
    vkn,ekn,_=kink(VGs,Ea); vkp,ekp,_=kink(-VGs[::-1],Ea[::-1])
    ps=None if None in (ekn,ekp) else ekn+ekp
    r=dict(case=c['name'],lam_planar=round(lam,1),true_pair=(round(phin,3),round(phip,3)),pred_read_n=ekn,pred_read_p=ekp,
           pred_shortfall=None if ps is None else c['Eg']-ps,obs_shortfall=c['Eg']-(c['rn']+c['rp']))
    out.append(r); print(json.dumps({k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()}),flush=True)
  json.dump(out,open(os.path.join(HERE,'forward_2d.json'),'w'),indent=1)
