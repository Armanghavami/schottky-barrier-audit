# tableE1.py (30 Nov 2026): Table E1 numbers from ambi_map.json + check of Eq.(12) delta ~ kT*Theta^2 at the kink.
import json, numpy as np
hbar=1.054571817e-34; m0=9.1093837e-31; q=1.602176634e-19; kB=8.617333e-5
T=345.0; kT=kB*T; m=0.12*m0
ell=hbar/np.sqrt(8*m*kT*q)*1e9   # nm
Eg=0.7437-4.774e-4*T**2/(T+235)
print(f"ell {ell:.3f} nm  kT {kT*1000:.1f} meV  Eg(345K) {Eg:.3f}")
res=json.load(open('ambi_map.json')); out=[]
for d in res:
    phin,lam,a=d['phin'],d['lam'],d['alpha']; php=Eg-phin
    thmin=ell*abs(phin-php)/(kT*lam) if phin>php else 0.0
    dpsi=a*d['Vk']; thk=ell*dpsi/(kT*lam); pred=phin-kT*thk**2
    out.append(dict(phin=phin,lam=lam,theta_min=thmin,theta_kink=thk,reading=d['Ek'],err=d['err'],slope_over_alpha=d['slope_over_alpha'],pred=pred))
    print(f"phin {phin:.2f} lam {lam:4.1f} Theta_min {thmin:5.2f} Theta_kink {thk:5.2f} reading {d['Ek']:.3f} err {d['err']:+.3f} pred(kT Th^2) {pred:.3f} diff {d['Ek']-pred:+.3f} trend/alpha {d['slope_over_alpha']:.2f}")
json.dump(out,open('tableE1.json','w'),indent=1)
