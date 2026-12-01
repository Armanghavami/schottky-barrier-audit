# analyse_pin.py: item 4. Kink readings vs true electron barrier for the MoS2-like top-contact scans (Eg 1.3, 285 nm SiO2).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import json, glob, sys, numpy as np
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from ambi import kink
rows=[]
for fn in sorted(f for f in glob.glob(os.path.join(HERE,'pin_mos2_*.json'))):
    d=json.load(open(fn)); p=d['params']; r=d['res']
    Ug=np.array([a['Ug'] for a in r]); Ea=np.array([a['Ea'] for a in r]); En=np.array([a['Ea_n'] for a in r])
    ok=np.abs(Ea)<1.5; Ug,Ea,En=Ug[ok],Ea[ok],En[ok]   # drop underflow points (deep depletion, |Ea| > 3 eV)
    VG=-Ug/0.13; o=np.argsort(VG); VG,Ea,En,Ug=VG[o],Ea[o],En[o],Ug[o]
    vk,ek,sl=kink(VG,Ea)
    rows.append(dict(phin=p['phin'],read=ek,kink_Ug=None if vk is None else float(-vk*0.13),Ea_max=float(Ea.max()),trend=sl/0.13 if sl is not None else None))
    print(json.dumps({k:(round(v,3) if isinstance(v,float) else v) for k,v in rows[-1].items()}))
ph=np.array([r['phin'] for r in rows]); rd=np.array([r['read'] for r in rows],float)
if len(rows)>=3 and np.all(np.isfinite(rd)):
    s=np.polyfit(ph,rd,1); print('slope d(read)/d(true) =',round(s[0],3),'offset',round(s[1],3)); rows.append(dict(slope=s[0],offset=s[1]))
json.dump(rows,open(os.path.join(HERE,'pin_summary.json'),'w'),indent=1)
# RESULT 11-30 (see NOTES_pin.md): reading right at phi_n 0.30 (0.293); below 0.2 eV the channel never reaches flat band
# in this model (gate range ~1 V on 285 nm SiO2, Boltzmann statistics, no subbands) and the kink reading is not usable.
