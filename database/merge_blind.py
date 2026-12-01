"""merge_blind.py (30 Nov 2026): add the pairs that only the blind extractor found (blind/blind_agreement.json,
kind 'new') to audit_db.json -> audit_db_v2.json, and print updated stats + per-verdict probabilities.
Same verdict rule and same uncertainty model as merge_audit.py / uncertainty.py."""
import json, math, os, collections
from statistics import median
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'audit_db.json')))
A = json.load(open(os.path.join(HERE, 'blind', 'blind_agreement.json')))

def classify(d, lo=0.10, hi=0.20):
    a = abs(d)
    if a <= lo + 1e-9: return 'pass'
    if a <= hi + 1e-9: return 'borderline'
    return 'fail short' if d < 0 else 'fail over'

META = {
 'Zhou WSe2 bottom': dict(ref='[37]', study='Zhou 2023 graphene/WSe2 (bottom contact)', group='Xu (CUHK)', family='TMD', channel='WSe2 (bottom-contact device)', contact='multilayer graphene, bottom', confidence='medium'),
 'Mleczko MoTe2 Ag': dict(ref='[46]', study='Mleczko 2019 MoTe2 Ag layer series', group='Pop (Stanford)', family='TMD', contact='Ag', confidence='medium'),
 'Pacheco re-analysis Si NW 20 nm (their ref 28) LBM': dict(ref='[54]', study='Pacheco-Sanchez 2022 JAP (re-analysis of Jeon et al. ESSDERC 2017 Si NW array)', group='Jimenez (UAB) / data Weber group (NaMLab Dresden)', family='group IV', channel='Si NW array d 20 nm (L 1 um)', contact='not stated', confidence='medium'),
 'Pacheco re-analysis Si NW 20 nm (their ref 45) LBM': dict(ref='[54]', study='Pacheco-Sanchez 2022 JAP (re-analysis of Jeon et al. Nano Lett 2015 Si NW array)', group='Jimenez (UAB) / data Weber group (NaMLab Dresden)', family='group IV', channel='Si NW array d 20 nm (L 6 um)', contact='not stated', confidence='medium'),
 'Penumatcha UTB Si': dict(ref='[16]', study='Penumatcha 2015 Nat Commun (UTB Si validation, data of Knoch et al.)', group='Appenzeller (Purdue)', family='group IV', channel='UTB Si 25 nm (SOI)', contact='metal (Knoch et al.)', confidence='high'),
}
new = []
for o in A:
    if o['kind'] != 'new': continue
    key = next(k for k in META if o['label'].startswith(k))
    m = dict(META[key])
    if key == 'Mleczko MoTe2 Ag': m['channel'] = 'MoTe2 ' + o['label'].split()[-1]
    d = o['delta']
    big, small = max(o['phi_n'], o['phi_p']), min(o['phi_n'], o['phi_p'])
    new.append(dict(m, method=o['method'], phi_n=o['phi_n'], phi_p=o['phi_p'], sum=o['sum'], gap=o['gap'], fb='not reported',
                    dVFB=None, note='found by blind extractor only (' + o['label'] + ')', delta=d, verdict=classify(d),
                    verdict_tight=classify(d, 0.05, 0.15), verdict_loose=classify(d, 0.15, 0.25),
                    larger_below_half_gap=big < o['gap'][0] / 2 - 0.05, larger_reading=big, smaller_reading=small, source='blind'))
for r in D: r.setdefault('source', 'original')
V2 = D + new
json.dump(V2, open(os.path.join(HERE, 'audit_db_v2.json'), 'w'), indent=1)

T = [r for r in V2 if r['verdict'] != 'not tested']
ARR = [r for r in T if r['method'] in ('AK', 'AX')]; FIT = [r for r in T if r['method'] == 'FIT']
C = lambda rs, k='verdict': dict(collections.Counter(r[k] for r in rs))
print('tested pairs', len(T), '(new', len(new), ')  studies', len(set(r['ref'] for r in T)))
print('ALL', C(T)); print('ARRHENIUS', len(ARR), C(ARR)); print('FIT', len(FIT), C(FIT))
for fam in ['group IV', 'TMD', 'other 2D', 'CNT', 'BP']:
    a = [r for r in ARR if r['family'] == fam]; f = [r for r in FIT if r['family'] == fam]
    print(f'  {fam:9s} ARR {len(a)} {C(a)} | FIT {len(f)} {C(f)}')
fs = [r for r in ARR if r['verdict'] == 'fail short']
print('Arrhenius fail-short deltas', sorted(r['delta'] for r in fs))
print('larger reading below Eg/2-0.05 among fail short:', sum(r['larger_below_half_gap'] for r in fs), 'of', len(fs),
      '; among pass:', sum(bool(r['larger_below_half_gap']) for r in T if r['verdict'] == 'pass'))
print('tight ARR', C(ARR, 'verdict_tight'), 'loose ARR', C(ARR, 'verdict_loose'))
print('tight FIT', C(FIT, 'verdict_tight'), 'loose FIT', C(FIT, 'verdict_loose'))
# uncertainty for all tested (same model as uncertainty.py)
SIG = {'high': 0.02, 'medium': 0.03, 'low': 0.05}
Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
def val(x): return (0.5 * (x[0] + x[1]), 0.5 * abs(x[1] - x[0])) if isinstance(x, list) else (x, 0.0)
P = []
for r in fs:
    s0 = SIG[r.get('confidence', 'medium')]; vn, hn = val(r['phi_n']); vp, hp = val(r['phi_p'])
    sig = math.sqrt(2 * s0 ** 2 + hn ** 2 + hp ** 2 + 0.02 ** 2); d = r['delta']
    p = 1 - ((Phi((0.2 - d) / sig) - Phi((-0.2 - d) / sig)))
    P.append((round(p, 3), r['channel'][:28], d))
print('P(fail) per fail-short Arrhenius pair:', sorted(P))
print('  holding at P>=0.97:', sum(p >= 0.97 for p, _, _ in P), 'of', len(P))
