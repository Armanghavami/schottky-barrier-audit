# analyse_sweep.py: error statistics of Eq. (12) and of the general WKB form against exact QM.
import json, numpy as np
from collections import defaultdict
kB=8.617333e-5
def load(n): return json.load(open(f'sweep_{n}.json'))
def stats(rows,label):
    e12=np.array([r['Ea_eq12']-r['Ea_qm'] for r in rows]); ew=np.array([r['Ea_wkb']-r['Ea_qm'] for r in rows])
    kT=np.array([kB*r['Tbar'] for r in rows])
    print(f"{label:38s} n={len(rows):4d} | Eq12-QM: median|.| {1000*np.median(abs(e12)):5.1f} meV, 90% {1000*np.percentile(abs(e12),90):5.1f}, max {1000*abs(e12).max():6.1f} | in kT: 90% {np.percentile(abs(e12)/kT,90):4.2f} max {(abs(e12)/kT).max():4.2f} | WKB-QM 90% {1000*np.percentile(abs(ew),90):5.1f} max {1000*abs(ew).max():5.1f}")
    return e12,ew,kT
M=load('main')
# validity: non-degenerate (reading above ~3 kT from Fermi level and channel band not at E_F)
def nondeg(r): kT=kB*r['Tbar']; return (r['phi']-r['dpsi'])>3*kT and r['Ea_qm']>3*kT
good=[r for r in M if nondeg(r)]; bad=[r for r in M if not nondeg(r)]
stats(M,'exp, all'); stats(good,'exp, non-degenerate'); stats(bad,'exp, degenerate (psi or Ea < 3kT)')
for tw in ['cryo','low','mid','high']: stats([r for r in good if r['tw']==tw],f'  window {tw}')
for ms in [0.05,0.12,0.26,0.5]: stats([r for r in good if r['ms']==ms],f'  mass {ms}')
for lam in [1,3,10,30,100]: stats([r for r in good if r['lam']==lam],f'  lambda {lam}')
for lo,hi in [(0,0.3),(0.3,1),(1,3),(3,10),(10,1e9)]: stats([r for r in good if lo<=r['Theta']<hi],f'  Theta {lo}-{hi}')
for lo,hi in [(0,0.03),(0.03,0.3),(0.3,3),(3,1e9)]: stats([r for r in good if lo<=r['ThD']<hi],f'  Theta^2/D {lo}-{hi}')
S=load('shapes')
for sh in ['tri','par']:
    for lo,hi in [(0,0.03),(0.03,0.3),(0.3,3),(3,1e9)]:
        rr=[r for r in S if r['shape']==sh and nondeg(r) and lo<=r['ThD']<hi]
        if rr: stats(rr,f'{sh} Theta^2/D {lo}-{hi}')
I=load('IF')
print('image force (lam, dpsi, phi): reading QM, WKB, Eq12(no IF), top lowering')
for r in I:
    if r['phi']==0.6: print(f"  lam {r['lam']:4.1f} dpsi {r['dpsi']:.3f} QM {r['Ea_qm']:.3f} WKB {r['Ea_wkb']:.3f} Eq12 {r['Ea_eq12']:.3f} top {r['top']:.3f}")
# signed systematic error vs Theta (mid window, Ge mass)
print('signed Eq12-QM (meV) vs Theta, mid window, m 0.12, non-degenerate:')
for r in sorted([r for r in good if r['tw']=='mid' and r['ms']==0.12 and r['phi']==0.6],key=lambda r:r['Theta']):
    print(f"   Th {r['Theta']:6.2f} Th2/D {r['ThD']:6.2f} {1000*(r['Ea_eq12']-r['Ea_qm']):+6.1f}")
