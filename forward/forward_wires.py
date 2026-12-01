# forward_wires.py: FORWARD test of the rule on the published wire pairs, using only geometry.
# Hypothesis H: the smaller published reading is the true smaller barrier; the larger true barrier is Eg - smaller.
# Simulate the ambipolar device (same open model as Table E1: exact WKB through an exponential spike, Landauer,
# both carriers) with the screening length from the device geometry (Eq. 8), apply the published kink procedure,
# and predict both readings and the sum shortfall. Compare with the published shortfall.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,os.path.join(HERE,'..','validation')); sys.path.insert(0,os.path.join(HERE,'..','validation'))
from ambi import kink
from model import trans, kB, q, h
Ts=np.array([295,320,340,360,380,400.])
def lam_gaa(d,tox,es,eo): return float(np.sqrt((2*es*d**2*np.log(1+2*tox/d)+eo*d**2)/(16*eo)))
def cur(VG,T,phin,Eg,alpha,lam,me,mh,VD=0.1):
    kT=kB*T; pp=Eg-phin; psi=phin-alpha*VG
    f=lambda e:1/(1+np.exp(np.clip(e/kT,-200,200)))
    E=np.linspace(min(psi,phin)-0.05,max(psi,phin)+40*kT,1500); In=np.trapezoid(trans(E,phin,psi,lam,me)*(f(E)-f(E+VD)),E)
    psh=Eg-psi; Eh=np.linspace(min(psh,pp)-0.05,max(psh,pp)+40*kT,1500); Ip=np.trapezoid(trans(Eh,pp,psh,lam,mh)*(f(Eh)-f(Eh+VD)),Eh)
    return In+Ip
def Ea_curve(phin,Eg,alpha,lam,me,mh,VGs):
    x=1/(kB*Ts); return np.array([-np.polyfit(x,[np.log(cur(v,T,phin,Eg,alpha,lam,me,mh)/T) for T in Ts],1)[0] for v in VGs])
if __name__=='__main__':
  cases=[
   dict(name='Al/Ge NW 35 nm, 13.5 nm Al2O3 (worked case [1])',Eg=0.66,read_n=0.27,read_p=0.075,d=35,tox=13.5,es=16,eo=9,me=0.12,mh=0.28),
   dict(name='Al/Ge NW 20 nm, 22 nm Al2O3 global gate (MSc thesis [60])',Eg=0.67,read_n=0.09,read_p=0.0,d=20,tox=22,es=16,eo=9,me=0.12,mh=0.28),
   dict(name='Al/Si NW 70 nm, 9 nm SiO2 ([40])',Eg=1.12,read_n=0.30,read_p=0.24,d=70,tox=9,es=11.7,eo=3.9,me=0.26,mh=0.39),
   dict(name='Al/Si0.5Ge0.5 NW 50 nm, 10.5 nm Al2O3 ([40])',Eg=0.95,read_n=0.143,read_p=0.158,d=50,tox=10.5,es=14,eo=9,me=0.2,mh=0.3),
  ]
  out=[]
  for c in cases:
      lam=lam_gaa(c['d'],c['tox'],c['es'],c['eo'])
      small_is_p = c['read_p']<=c['read_n']
      for alpha in [0.13,0.3]:
          if small_is_p: phip=max(c['read_p'],0.0); phin=c['Eg']-phip
          else: phin=c['read_n']; phip=c['Eg']-phin
          VGs=np.round(np.arange(-8,10.01,0.1),2)*(0.13/alpha)
          Ea=Ea_curve(phin,c['Eg'],alpha,lam,c['me'],c['mh'],VGs)
          vkn,ekn,_=kink(VGs,Ea); vkp,ekp,_=kink(-VGs[::-1],Ea[::-1])
          pred_sum=None if (ekn is None or ekp is None) else ekn+ekp
          r=dict(case=c['name'],lam_eq8=round(lam,1),alpha=alpha,true_pair=(round(phin,3),round(phip,3)),pred_read_n=ekn,pred_read_p=ekp,
                 pred_shortfall=None if pred_sum is None else c['Eg']-pred_sum,obs_shortfall=c['Eg']-(c['read_n']+c['read_p']))
          out.append(r); print(json.dumps({k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()}),flush=True)
  json.dump(out,open(os.path.join(HERE,'forward_wires.json'),'w'),indent=1)
