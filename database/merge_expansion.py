"""merge_expansion.py (1 Dec 2026): add the testable pairs of the expansion search (audit/blind/expansion_pairs.json,
values checked against the papers) to audit_db_v2.json -> audit_db_v3.json; print updated stats and verdict probabilities.
Same verdict rule and uncertainty model as merge_audit.py / uncertainty.py / merge_blind.py."""
import json, math, os, collections, sys
from statistics import median
HERE = os.path.dirname(os.path.abspath(__file__))
V2 = json.load(open(os.path.join(HERE, 'audit_db_v2.json')))
E = json.load(open(os.path.join(HERE, 'blind', 'expansion_pairs.json')))
def classify(d, lo=0.10, hi=0.20):
    a = abs(d)
    if a <= lo + 1e-9: return 'pass'
    if a <= hi + 1e-9: return 'borderline'
    return 'fail short' if d < 0 else 'fail over'
def delta(s, g):
    return s - g[0] if s < g[0] else (s - g[1] if s > g[1] else 0.0)
# study metadata, gap ranges and confidence (set after checking values against the papers)
META = [
 dict(key='SiO2 shell', ref='[63]', study='Ghosh 2025 ACS AEM (NiSi2/Si NW, SiO2 shell)', group='Georgiev (HZDR)', family='group IV', channel='Si NW ~40 nm, SiO2 shell', contact='NiSi2', method='AK', gap=[1.10, 1.14], confidence='high'),
 dict(key='Al2O3 shell', ref='[63]', study='Ghosh 2025 ACS AEM (NiSi2/Si NW, SiO2+Al2O3 shell)', group='Georgiev (HZDR)', family='group IV', channel='Si NW ~40 nm, SiO2+Al2O3 shell', contact='NiSi2', method='AK', gap=[1.10, 1.14], confidence='high'),
 dict(key='8.9 nm', ref='[64]', study='Wang F. 2016 APL (G/MoTe2/G)', group='He (NCNST Beijing)', family='TMD', channel='MoTe2 8.9 nm', contact='graphene', method='AK', gap=[0.88, 1.0], confidence='high'),
 dict(key='9.4 nm', ref='[64]', study='Wang F. 2016 APL (G/MoTe2/G)', group='He (NCNST Beijing)', family='TMD', channel='MoTe2 9.4 nm', contact='graphene', method='AK', gap=[0.88, 1.0], confidence='high'),
 dict(key='6.2 nm', ref='[64]', study='Wang F. 2016 APL (G/MoTe2/G)', group='He (NCNST Beijing)', family='TMD', channel='MoTe2 6.2 nm', contact='graphene', method='AK', gap=[0.88, 1.0], confidence='high'),
]
OVR = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}   # optional checked values {key: [phi_n, phi_p]}
new = []
for e in E:
    if e.get('inclusion_status') != 'testable': continue
    txt = json.dumps(e)
    m = next(mm for mm in META if (mm['key'] in e.get('gate_stack', '') + e.get('channel_thickness_or_diameter', '')))
    pn, pp = OVR.get(m['key'], [e['phi_n_eV'], e['phi_p_eV']])
    s = pn + pp; d = round(delta(s, m['gap']), 3)
    r = {k: v for k, v in m.items() if k != 'key'}
    r.update(phi_n=pn, phi_p=pp, sum=round(s, 3), fb='not reported', dVFB=None, note='expansion search, 1 Dec 2026',
             delta=d, verdict=classify(d), verdict_tight=classify(d, 0.05, 0.15), verdict_loose=classify(d, 0.15, 0.25),
             larger_below_half_gap=max(pn, pp) < m['gap'][0] / 2 - 0.05, larger_reading=max(pn, pp), smaller_reading=min(pn, pp),
             source='expansion')
    new.append(r)
V3 = V2 + new
json.dump(V3, open(os.path.join(HERE, 'audit_db_v3.json'), 'w'), indent=1)
T = [r for r in V3 if r['verdict'] != 'not tested']
ARR = [r for r in T if r['method'] in ('AK', 'AX')]; FIT = [r for r in T if r['method'] == 'FIT']
C = lambda rs, k='verdict': dict(collections.Counter(r[k] for r in rs))
for r in new: print('NEW', r['channel'], r['phi_n'], r['phi_p'], r['sum'], r['gap'], r['delta'], r['verdict'])
print('tested', len(T), 'studies', len(set(r['ref'] for r in T)), 'groups', len(set(r['group'] for r in T)))
print('ARR', len(ARR), C(ARR), '| FIT', len(FIT), C(FIT))
for fam in ['group IV', 'TMD', 'other 2D', 'CNT', 'BP']:
    a = [r for r in ARR if r['family'] == fam]; f = [r for r in FIT if r['family'] == fam]
    print(f'  {fam:9s} ARR {len(a)} {C(a)} | FIT {len(f)} {C(f)}')
fs = [r for r in ARR if r['verdict'] == 'fail short']
print('fail-short deltas', min(r['delta'] for r in fs), max(r['delta'] for r in fs))
refs_arr = sorted(set(r['ref'] for r in ARR)); refs_fail = sorted(set(r['ref'] for r in fs))
print('studies with ARR pairs', len(refs_arr), 'with failing', len(refs_fail), refs_fail)
print('groups with failing ARR', sorted(set(r['group'] for r in fs)))
print('larger<Eg/2-0.05 among fail', sum(r['larger_below_half_gap'] for r in fs), 'of', len(fs))
print('smaller median', median(r['smaller_reading'] for r in fs), 'n<0.1', sum(r['smaller_reading'] < 0.1 for r in fs),
      'larger median', median(r['larger_reading'] for r in fs), 'max', max(r['larger_reading'] for r in fs))
ps = [r for r in T if r['verdict'] == 'pass']
print('pass medians', median(r['smaller_reading'] for r in ps), median(r['larger_reading'] for r in ps))
print('tight ARR', C(ARR, 'verdict_tight'), 'loose ARR', C(ARR, 'verdict_loose'))
SIG = {'high': 0.02, 'medium': 0.03, 'low': 0.05}
Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
def val(x): return (0.5 * (x[0] + x[1]), 0.5 * abs(x[1] - x[0])) if isinstance(x, list) else (x, 0.0)
P = []
for r in fs:
    s0 = SIG[r.get('confidence', 'medium')]; vn, hn = val(r['phi_n']); vp, hp = val(r['phi_p'])
    sig = math.sqrt(2 * s0 ** 2 + hn ** 2 + hp ** 2 + 0.02 ** 2); d = r['delta']
    P.append(1 - (Phi((0.2 - d) / sig) - Phi((-0.2 - d) / sig)))
print('P>=0.97:', sum(p >= 0.97 for p in P), 'of', len(P))
g = [(abs(r['delta']) - 0.1) / (sum(r['gap']) / 2) for r in fs]; ge = [abs(r['delta']) - 0.1 for r in fs]
print('gap reduction needed eV', round(min(ge), 2), round(max(ge), 2), 'share', round(min(g), 2), round(max(g), 2))
