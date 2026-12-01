"""Compare the blind re-extraction (blind_extraction.json) with the audit database (db/audit_db.json).
Same gaps and same verdict rule (classify) as db/merge_audit.py. Writes blind_agreement.json and prints a summary."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'blind_extraction.json')))
D = json.load(open(os.path.join(HERE, '..', 'audit_db.json')))

def classify(d, lo=0.10, hi=0.20):
    a = abs(d)
    if a <= lo + 1e-9: return 'pass'
    if a <= hi + 1e-9: return 'borderline'
    return 'fail short' if d < 0 else 'fail over'

def delta(s, gap):
    g0, g1 = gap
    return s - g0 if s < g0 else (s - g1 if s > g1 else 0.0)

def mid(x):
    return None if x is None else ((x[0] + x[1]) / 2 if isinstance(x, list) else x)

def bp_gap(t):
    import math
    n = t / 0.53; g = 2.12 - 1.76 * math.cos(math.pi / (n + 1)); return [round(g, 3), round(g + 0.10, 3)]

def dbrow(study, channel, contact=None):
    for r in D:
        if r['study'].startswith(study) and r['channel'].startswith(channel) and (contact is None or r['contact'].startswith(contact)):
            return r
    raise KeyError((study, channel, contact))

# blind index -> (db row or None, gap, label, method, kind)
# kind: 'match' (same pair as db), 'alt' (alternative extraction of a db pair), 'new' (pair not in db)
M = []
def m(i, row, gap, label, meth, kind):
    M.append((i, row, gap, label, meth, kind))

m(0, dbrow('Behrle/TU Wien', 'Ge NW'), [0.62, 0.66], 'Al/Ge NW, paper, 3D TE', 'AK', 'match')
m(1, dbrow('Behrle/TU Wien', 'Ge NW'), [0.62, 0.66], 'Al/Ge NW, paper, 1D Landauer', 'AK', 'alt')
m(2, dbrow('Behrle thesis Al/Si', 'Si NW'), [1.10, 1.12], 'Al/Si NW, thesis', 'AK', 'match')
m(3, dbrow('Behrle thesis Al/SiGe', 'Si0.5'), [0.90, 1.00], 'Al/SiGe NW, thesis', 'AK', 'match')
m(4, dbrow('Behrle/TU Wien', 'Ge NW'), [0.62, 0.66], 'Al/Ge NW, thesis, 3D TE', 'AK', 'alt')
m(5, dbrow('Behrle/TU Wien', 'Ge NW'), [0.62, 0.66], 'Al/Ge NW, thesis, 1D Landauer', 'AK', 'alt')
m(6, dbrow('Zhou 2023', 'WSe2'), [1.20, 1.30], 'Zhou WSe2 top contact', 'AK', 'match')
m(7, None, [1.20, 1.30], 'Zhou WSe2 bottom contact (SI Fig 9f)', 'AK', 'new')
for i, L in zip([9, 10, 11], ['2L', '3L', '4L']):
    m(i, dbrow('Tunga', 'MoTe2 ' + L), [1.0, 1.2], 'Tunga MoTe2 ' + L, 'FIT', 'match')
for i, c in zip(range(12, 18), ['Ag', 'Ti', 'Cr', 'Au', 'Ni', 'Pt']):
    m(i, dbrow('Mleczko', 'MoTe2', c), [0.88, 1.0], 'Mleczko MoTe2 ' + c, 'FIT', 'match')
# Mleczko Ag layer series (SI Fig S4b): gap by thickness (2H-MoTe2: ~1.1 eV at 2-3L, ~1.0 at 5-6L, 0.88-1.0 thick)
for i, L, g in [(18, '3L', [1.00, 1.15]), (19, '5L', [0.93, 1.05]), (20, '6L', [0.92, 1.03]), (21, '11L', [0.88, 1.0]),
                (22, '14L', [0.88, 1.0]), (23, '15L', [0.88, 1.0]), (24, '17L', [0.88, 1.0])]:
    m(i, None, g, 'Mleczko MoTe2 Ag ' + L, 'FIT', 'new')
for i, (ch, c) in zip(range(26, 33), [('MoTe2 few', 'Cr'), ('MoTe2 few', 'graphene'), ('MoTe2 few', 'graphene/Cr'),
                                       ('MoTe2 1L', 'Pd/Au'), ('MoTe2 1L', 'graphene/Pd'), ('MoTe2 1L on hBN', 'Pd/Au'),
                                       ('MoTe2 1L on hBN', 'graphene/Pd')]):
    r = dbrow('Wang J. 2019', ch, c)
    m(i, r, r['gap'], 'Wang J MoTe2 ' + ch[6:] + ' ' + c, 'AK', 'match')
m(33, dbrow('Pradhan', 'ReSe2'), [1.19, 1.37], 'Pradhan ReSe2', 'AK', 'match')
m(34, dbrow('Niu', 'Te'), [0.35, 0.5], 'Niu Te', 'AX', 'match')
m(35, dbrow('Gangavarapu', 'SWCNT'), [0.49, 0.65], 'Gangavarapu CNT', 'AX', 'match')
m(36, dbrow('Pacheco', 'SWCNT network d1'), [0.9, 1.3], 'Pacheco CNT d1 LBM', 'AK', 'match')
m(37, dbrow('Pacheco', 'SWCNT network d1'), [0.9, 1.3], 'Pacheco CNT d1 3D AEM', 'AK', 'alt')
m(38, dbrow('Pacheco', 'SWCNT network d2'), [0.6, 1.3], 'Pacheco CNT d2 LBM', 'AK', 'match')
m(39, dbrow('Pacheco', 'SWCNT network d2'), [0.6, 1.3], 'Pacheco CNT d2 3D AEM', 'AK', 'alt')
m(40, None, [1.10, 1.14], 'Pacheco re-analysis Si NW 20 nm (their ref 28) LBM', 'AK', 'new')
m(41, None, [1.10, 1.14], 'Pacheco re-analysis Si NW 20 nm (their ref 28) 3D AEM', 'AK', 'alt-new')
m(42, None, [1.10, 1.14], 'Pacheco re-analysis Si NW 20 nm (their ref 45) LBM', 'AK', 'new')
m(43, None, [1.10, 1.14], 'Pacheco re-analysis Si NW 20 nm (their ref 45) 3D AEM', 'AK', 'alt-new')
m(44, None, [1.10, 1.14], 'Penumatcha UTB Si 25 nm validation', 'FIT', 'new')
pen = [(45, 'BP 4 nm', 'Pd'), (46, 'BP 4 nm', 'Pd'), (47, 'BP 6 nm', 'Pd'), (48, 'BP 7 nm', 'Pd'), (49, 'BP 8 nm', 'Pd'),
       (50, 'BP 11 nm', 'Pd'), (51, 'BP 12 nm', 'Pd'), (52, 'BP 5 nm', 'perm'), (53, 'BP 5 nm', 'perm'),
       (54, 'BP 6 nm', 'perm'), (55, 'BP 6 nm', 'perm'), (56, 'BP 6.5 nm', 'perm'), (57, 'BP 7.25 nm', 'perm'),
       (58, 'BP 7.25 nm', 'perm'), (60, 'BP 9 nm', 'perm'), (61, 'BP 12 nm', 'perm'), (62, 'BP 12 nm', 'perm')]
for i, ch, c in pen:
    r = dbrow('Penumatcha', ch, c)
    m(i, r, r['gap'], 'Penumatcha ' + ch + ' ' + c, 'FIT', 'match')
m(63, dbrow('Yan 2017', 'BP'), dbrow('Yan 2017', 'BP')['gap'], 'Yan BP 10 nm', 'FIT', 'match')

out = []
for i, r, gap, label, meth, kind in M:
    b = B[i]; pn, pp = b['phi_n_eV'], b['phi_p_eV']
    s = pn + pp; d = delta(s, gap)
    rec = dict(blind_index=i, label=label, kind=kind, method=meth, phi_n=pn, phi_p=pp, sum=round(s, 3), gap=gap,
               delta=round(d, 3), verdict=classify(d), value_source=b['value_source'])
    if r is not None:
        dn, dp = mid(r['phi_n']), mid(r['phi_p'])
        def inr(x, v):
            return (x[0] - 0.02 <= v <= x[1] + 0.02) if isinstance(x, list) else abs(x - v) <= 0.02
        rec.update(db_phi_n=r['phi_n'], db_phi_p=r['phi_p'], db_sum=r['sum'], db_verdict=r['verdict'],
                   dphi_n=round(pn - dn, 3), dphi_p=round(pp - dp, 3),
                   within_db_range=bool(inr(r['phi_n'], pn) and inr(r['phi_p'], pp)),
                   verdict_agrees=(classify(d) == r['verdict']))
    out.append(rec)
json.dump(out, open(os.path.join(HERE, 'blind_agreement.json'), 'w'), indent=1)

for k in ['match', 'alt', 'new', 'alt-new']:
    rs = [o for o in out if o['kind'] == k]
    print(f'== {k}: {len(rs)}')
    for o in rs:
        extra = f"db {o.get('db_phi_n')}/{o.get('db_phi_p')} {o.get('db_verdict','')} agree={o.get('verdict_agrees','')} inrange={o.get('within_db_range','')}" if 'db_sum' in o else ''
        print(f"  {o['label'][:52]:52s} {o['phi_n']}/{o['phi_p']} sum {o['sum']} gap {o['gap']} d {o['delta']:+.3f} {o['verdict']:11s} {extra}")
mt = [o for o in out if o['kind'] == 'match']
import statistics as st
dv = [abs(o['dphi_n']) for o in mt] + [abs(o['dphi_p']) for o in mt]
print('match pairs', len(mt), 'verdict agree', sum(o['verdict_agrees'] for o in mt),
      'within range', sum(o['within_db_range'] for o in mt),
      'median |dphi| (vs db midpoint)', round(st.median(dv), 4), 'max', round(max(dv), 3))
