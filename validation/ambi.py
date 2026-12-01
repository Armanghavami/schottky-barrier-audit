# ambi.py (30 Nov 2026): published kink procedure on an AMBIPOLAR contact (electrons + holes, one band diagram,
# phi_p = Eg - phi_n), no leakage. Trend fitted on the 5 points after the Ea maximum (as in [1] / twin6), kink = first
# departure > 20 meV. Reports the reading, the trend slope / alpha (detector), and Ea at true flat band.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from model import kB,Eg,current
Ts=np.array([295,320,340,360,380,400.])
def Ea_curve(phin,lam,alpha,VGs,VFB=0.0,VD=0.1,M=1.0):
    x=1/(kB*Ts); out=[]
    for vg in VGs:
        y=[]
        for T in Ts:
            In,Ip,IL=current(vg,T,phin=phin,VFB=VFB,alpha=alpha,lam=lam,M=M,VD=VD,AL=0.0,pinned=False)
            y.append(np.log((In+Ip)/T))
        out.append(-np.polyfit(x,np.array(y),1)[0])
    return np.array(out)
def kink(VGs,Ea):
    i0=int(np.argmax(Ea)); seg=slice(i0+1,i0+6)
    pp=np.polyfit(VGs[seg],Ea[seg],1); dev=Ea-np.polyval(pp,VGs)
    for i in range(i0+6,len(VGs)):
        if dev[i]>0.02: return float(VGs[i]),float(Ea[i]),float(-pp[0])
    return None,None,float(-pp[0])
if __name__=='__main__':
    res=[]; alpha=0.13; VGs=np.round(np.arange(-5,8.01,0.1),2)
    for phin in [0.3,0.45,0.55,0.6]:
        for lam in [1.5,3,6,15,40]:
            Ea=Ea_curve(phin,lam,alpha,VGs)
            vk,ek,sl=kink(VGs,Ea)
            efb=float(Ea[np.argmin(abs(VGs-0.0))])
            r=dict(phin=phin,lam=lam,alpha=alpha,Vk=vk,Ek=ek,err=None if ek is None else ek-phin,trend_slope=sl,slope_over_alpha=sl/alpha,
                   Vmax=float(VGs[np.argmax(Ea)]),Eamax=float(Ea.max()),Ea_at_FB=efb)
            res.append(r); print(phin,lam,'max %.3f@%.1f'%(Ea.max(),VGs[np.argmax(Ea)]),'kink',vk,None if ek is None else round(ek,3),'err',None if ek is None else round(ek-phin,3),'trend/alpha %.2f'%(sl/alpha),'Ea@FB %.3f'%efb,flush=True)
    json.dump(res,open(os.path.join(HERE,'ambi_map.json'),'w'),indent=1)
