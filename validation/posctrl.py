# posctrl.py (30 Nov 2026): positive/negative control of the barrier-sum and one-flat-band checks on model devices
# whose barriers are known. Uses the exact-QM ambipolar Ea(V_G) curves of v9/ambi_qm.json (both carriers, phi_p =
# Eg(T) - phi_n, alpha 0.13 eV/V, true flat band V_FB = 0 for both carriers, 295-400 K, ln(I/T)).
# Electron kink: kink() of Appendix E on the curve as is; hole kink: same criterion on the mirrored curve.
# True activation-energy values: phi_n (fixed) and the ln(I/T) Arrhenius slope of exp(-(Eg(T)-phi_n)/kT)/... i.e.
# Eg0_lin - phi_n (a barrier that follows the gap reads its linear extrapolation to 0 K).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,os.path.join(HERE,'..','validation')); sys.path.insert(0,os.path.join(HERE,'..','validation'))
from ambi import kink
from model import Eg
kB=8.617333e-5; Ts=np.array([295,320,340,360,380,400.]); alpha=0.13
x=1/(kB*Ts); Eg_act=-np.polyfit(x,-np.array([Eg(T) for T in Ts])*x,1)[0]   # activation energy of exp(-Eg(T)/kT)
kTm=kB*345
res=[]
for d in json.load(open(os.path.join(HERE,'ambi_qm.json'))):
    VG=np.array(d['VGs']); Ea=np.array(d['Ea']); pn=d['phin']
    if pn<0.4: continue   # phi_n = 0.30: the larger (hole) barrier gives no kink inside -3..7 V
    vn,en,_=kink(VG,Ea)
    vpm,ep,_=kink(-VG[::-1],Ea[::-1]); vp=None if vpm is None else -vpm
    tn=pn; tp=Eg_act-pn
    if en is None or ep is None:
        res.append(dict(phin=pn,lam=d['lam'],note='no kink on one branch: pair not extractable')); continue
    s=en+ep; dsum=s-Eg_act; sumv='pass' if abs(dsum)<=0.1 else ('borderline' if abs(dsum)<=0.2 else 'fail')
    dv=vn-vp; allow=max(Eg_act-en-ep,0)/alpha
    if abs(dv)*alpha<=2*kTm: fb='pass'
    elif abs(dv)>allow+2*kTm/alpha: fb='fail'
    else: fb='fail strictly, allowed by shortfall'
    err_n=en-tn; err_p=ep-tp; good=bool(abs(err_n)<=0.05 and abs(err_p)<=0.05)
    res.append(dict(phin=pn,lam=d['lam'],read_n=float(en),read_p=float(ep),true_n=tn,true_p=float(tp),err_n=float(err_n),err_p=float(err_p),Vk_n=vn,Vk_p=vp,
                    sum_minus_gap=dsum,sum_verdict=sumv,fb_spacing_V=dv,fb_verdict=fb,both_readings_within_50meV=good))
print(f"Eg activation value over 295-400 K: {Eg_act:.3f} eV (Eg(345 K) = {Eg(345):.3f})")
print(" phin  lam | read_n  err_n | read_p  err_p | sum-gap  verdict | Vk_n  Vk_p  spacing  FB | readings right?")
for r in res:
    if 'note' in r: print(f" {r['phin']:.2f} {r['lam']:5.1f} | {r['note']}"); continue
    print(f" {r['phin']:.2f} {r['lam']:5.1f} | {r['read_n']:.3f} {r['err_n']:+.3f} | {r['read_p']:.3f} {r['err_p']:+.3f} | {r['sum_minus_gap']:+.3f} {r['sum_verdict']:10s} | {r['Vk_n']:+.1f} {r['Vk_p']:+.1f} {r['fb_spacing_V']:+.1f} {r['fb_verdict'][:4]:4s} | {r['both_readings_within_50meV']}")
# confusion: does the sum check (pass) coincide with readings being right?
import collections
c=collections.Counter((r['both_readings_within_50meV'],r['sum_verdict']) for r in res if 'note' not in r); print('sum check vs truth:',dict(c))
c=collections.Counter((r['both_readings_within_50meV'],r['fb_verdict'][:4]) for r in res if 'note' not in r); print('flat-band check vs truth:',dict(c))
c=collections.Counter((r['both_readings_within_50meV'],r['sum_verdict']=='pass' and r['fb_verdict']=='pass') for r in res if 'note' not in r); print('both checks pass vs truth:',dict(c))
json.dump(dict(Eg_act=float(Eg_act),rows=res),open('posctrl.json','w'),indent=1)
