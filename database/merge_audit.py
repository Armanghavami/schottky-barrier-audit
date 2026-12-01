"""Merge the barrier-pair audit into one table and compute the statistics.

Inputs: Table 1 of the paper (entered below by hand) plus the three search files
groupIV.json, tmd.json, bp_cnt_other.json (pairs read from the literature).
Outputs: audit_db.json, audit_db.csv, audit_stats.txt (same folder).

Rules (stated in the paper, Section 3 and Appendix H):
- A pair = one contact type on one channel (material + thickness) in one study.
- Tested against the barrier sum only if both values are read at a flat band / kink,
  or extrapolated to flat band, or are fitted barrier parameters; values read at a
  fixed gate voltage away from flat band, secondary quotes and figure-only values are
  listed but not tested.
- Gap range = literature range for that material and thickness; flakes thinner than
  about 5 nm get +0.1 eV on the upper end (exciton binding: transport gap above optical).
  Black phosphorus: E11(N) = 2.12 - 1.76 cos(pi/(N+1)) eV (Zhang et al. 2017), N = t/0.53 nm,
  range [E11, E11 + 0.1].
- Delta = distance of the sum from the gap range (negative = short, positive = over).
  |Delta| <= 0.10 pass, 0.10-0.20 borderline, > 0.20 fail. Sensitivity with (0.05, 0.15)
  and (0.15, 0.25).
- Extra detector: the larger reading below Eg/2 - 0.05 is impossible for two interface
  barriers of one junction (their sum would fall short of Eg by more than 0.1 eV).
"""
import json, csv, math, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))


def e11_bp(t_nm):
    n = t_nm / 0.53
    return 2.12 - 1.76 * math.cos(math.pi / (n + 1))


def bp_gap(t_nm):
    g = e11_bp(t_nm)
    return [round(g, 3), round(g + 0.10, 3)]


# ---- every pair, with the numbers used -------------------------------------------
# method: AK = Arrhenius kink / flat band, AX = Arrhenius extrapolated to flat band (phi_B0),
#         FIT = barrier parameters from a transfer-curve model, FG = fixed gate (not tested),
#         SEC = secondary or figure only (not tested), NB = flat bands only, no barriers
P = []


def add(**k):
    k.setdefault('fb', 'not reported')
    k.setdefault('dVFB', None)
    k.setdefault('note', '')
    k.setdefault('conf', 'medium')
    P.append(k)


# Table 1 of the paper (six studies)
add(ref='[1]', study='Behrle/TU Wien Al/Ge NW (worked case)', group='TU Wien (Weber)', fam='group IV',
    mat='Ge NW 35 nm', contact='Al', method='AK', phin=(0.18, 0.32), php=(0.05, 0.10),
    sums=(0.24, 0.38), gap=[0.62, 0.66], fb='fail', dVFB='2.2-6 V', conf='high',
    note='one device sums to 0.60')
add(ref='[40]', study='Behrle thesis Al/Si NW', group='TU Wien (Weber)', fam='group IV', mat='Si NW',
    contact='Al', method='AK', phin=0.30, php=0.24, gap=[1.10, 1.12], fb='fail', dVFB='4 V', conf='high')
add(ref='[40]', study='Behrle thesis Al/SiGe NW', group='TU Wien (Weber)', fam='group IV', mat='Si0.5Ge0.5 NW',
    contact='Al', method='AK', phin=0.143, php=0.158, gap=[0.90, 1.00], fb='fail', dVFB='4 V', conf='high')
add(ref='[37]', study='Zhou 2023 graphene/WSe2', group='Xu (CUHK)', fam='TMD', mat='WSe2 6.2 nm',
    contact='multilayer graphene', method='AK', phin=0.079, php=0.142, gap=[1.20, 1.30], fb='fail', dVFB='20 V',
    conf='high')
add(ref='[38]', study='Jang 2022 SnSe2/MoS2', group='Hwang (KIST)', fam='TMD', mat='MoS2 multilayer', contact='Cl-doped SnSe2',
    method='AK', phin=0.42, php=0.78, gap=[1.20, 1.30], conf='high')
for nl, pn, pp in [(2, 0.62, 0.59), (3, 0.56, 0.54), (4, 0.53, 0.48)]:
    add(ref='[39]', study='Tunga 2023 MoTe2 2-4L compact-model fit', group='Zhu/Rakheja (UIUC)', fam='TMD', mat=f'MoTe2 {nl}L',
        contact='metal', method='FIT', phin=pn, php=pp, gap=[1.00, 1.20], fb='separate fit parameters',
        dVFB='0.4-1.2 V (parameters, no gate coupling)', conf='high')
for m, pn, pp in [('Ag', 0.29, 0.51), ('Ti', 0.43, 0.48), ('Cr', 0.47, 0.49), ('Au', 0.36, 0.58),
                  ('Ni', 0.51, 0.57), ('Pt', 0.43, 0.49)]:
    add(ref='[46]', study='Mleczko 2019 six metals MoTe2', group='Pop (Stanford)', fam='TMD', mat='MoTe2 multilayer',
        contact=m, method='FIT', phin=pn, php=pp, gap=[0.88, 1.00], conf='high',
        **({'sums': (1.07, 1.07)} if m == 'Ni' else {}))  # Table 1 sum from unrounded values

# ---- extended search ----------------------------------------------------------------
W = dict(ref='[47]', study='Wang J. 2019 Adv Sci', group='He (NCNST Beijing)', fam='TMD', method='AK',
         fb='authors: the two kinks cannot share a flat band', conf='medium',
         note='authors take one value of each pair as a barrier, the other as an effective injection barrier')
for mat, c, pn, pp, gap in [
        ('MoTe2 few-layer', 'Cr/Au', 0.1225, 0.2059, [0.90, 1.10]),
        ('MoTe2 few-layer', 'graphene', 0.0602, 0.1154, [0.90, 1.10]),
        ('MoTe2 few-layer', 'graphene/Cr', 0.0283, 0.0626, [0.90, 1.10]),
        ('MoTe2 1L', 'Pd/Au', 0.1111, 0.1664, [1.10, 1.60]),
        ('MoTe2 1L', 'graphene/Pd', 0.0543, 0.1305, [1.10, 1.60]),
        ('MoTe2 1L on hBN', 'Pd/Au', 0.0693, 0.3405, [1.10, 1.60]),
        ('MoTe2 1L on hBN', 'graphene/Pd', 0.0638, 0.0769, [1.10, 1.60])]:
    add(**W, mat=mat, contact=c, phin=pn, php=pp, gap=gap)
add(ref='[50]', study='Pradhan 2018 Sci Rep', group='Balicas (NHMFL)', fam='TMD', mat='ReSe2 10L (6.7 nm)',
    contact='Cr/Au', method='AK', phin=0.016, php=0.20, gap=[1.19, 1.37], fb='figure only', conf='high',
    note='authors call the 0.2 eV hole barrier unexpected; barrier taken where Ea(V_G) leaves the line')
add(ref='[51]', study='Niu 2025 Adv Mater', group='Ye (Purdue)', fam='other 2D', mat='Te ~6 nm',
    contact='Ni (NiTe_x)', method='AX', phin=0.0387, php=0.0217, gap=[0.35, 0.50], fb='not reported',
    note='n and p values from different devices with the same contact')
add(ref='[53]', study='Gangavarapu 2017 IEEE TED', group='Naik (IISc)', fam='CNT', mat='SWCNT d~1.4 nm',
    contact='few-layer graphene', method='AX', phin=0.045, php=-0.045, gap=[0.49, 0.65], fb='not reported',
    note='example device pair; 8 n-type devices -0.080..+0.065, 7 p-type -0.110..+0.040 (different devices); '
         'V_D = 1 V')
for lab, pn, pp, gap in [('d1 (6,5)-rich 0.76 nm', 0.045, 0.075, [0.90, 1.30]),
                         ('d2 0.76-1.31 nm', 0.078, 0.09, [0.60, 1.30])]:
    add(ref='[54]', study='Pacheco-Sanchez 2022 JAP', group='Jimenez (UAB) / data Zaumseil', fam='CNT',
        mat='SWCNT network ' + lab, contact='not stated', method='AK', phin=pn, php=pp, gap=gap,
        conf='low', note='figure read; network with tube-tube junctions; 1D Landauer values (3D AEM lower)')
# black phosphorus, fits
PEN = dict(ref='[16]', study='Penumatcha 2015 Nat Commun', group='Appenzeller (Purdue)', fam='BP', method='FIT',
           note='authors take the sum as the gap; lambda fixed at 10 nm; single temperature; figure read')
for c, t, pn, pp in [('Pd', 4, (0.63, 0.67), (0.30, 0.31)), ('Pd', 6, 0.55, 0.25), ('Pd', 7, 0.45, 0.17),
                     ('Pd', 8, 0.44, 0.17), ('Pd', 11, 0.43, 0.17), ('Pd', 12, 0.30, 0.15),
                     ('permalloy', 5, (0.53, 0.55), (0.20, 0.23)), ('permalloy', 6, (0.44, 0.46), 0.16),
                     ('permalloy', 6.5, 0.53, 0.25), ('permalloy', 7.25, (0.43, 0.44), (0.16, 0.18)),
                     ('permalloy', 8, (0.34, 0.41), (0.14, 0.16)), ('permalloy', 9, 0.40, 0.12),
                     ('permalloy', 12, (0.31, 0.32), 0.12)]:
    add(**PEN, mat=f'BP {t} nm', contact=c, phin=pn, php=pp, gap=bp_gap(t))
add(ref='[43]', study='Yan 2017 Chin Phys Lett', group='Chen J.-H. (Peking)', fam='BP', mat='BP 10 nm, hBN',
    contact='Cr/Au', method='FIT', phin=0.321, php=0.399, gap=bp_gap(10),
    note='single-temperature Landauer model; electron value at flat band, hole value at minimum conductance')
add(ref='[52]', study='Wang C.-H. 2018 Nano Lett', group='Pop (Stanford)', fam='BP', mat='BP 4.5-6.5 nm',
    contact='Sc', method='FIT', phin=(0.02, 0.03), php=(0.46, 0.47), gap=[round(e11_bp(6.5), 3), round(e11_bp(4.5) + 0.1, 3)],
    note='unipolar n-type device, so the hole value is weakly constrained; gap ~0.5 assumed by authors')

# listed, not tested
for ref, study, grp, fam, mat, c, meth, pn, pp, why in [
        ('[56]', 'Boeckle 2022 Adv Electron Mater', 'TU Wien (Weber)', 'group IV', 'Si NW ~71-80 nm', 'Al', 'FG', 0.119, 0.082,
         'read in the on-states at V_G = +-40 V; off-point Ea > 0.56 eV'),
        ('[57]', 'Bazikova 2025 thesis', 'TU Wien (Weber)', 'group IV', 'Si NW 71 nm', 'Al', 'FG', 0.14, 0.05,
         'read at V_G = +-5 V; off-point Ea 0.55 eV'),
        ('[58]', 'Wind 2025 thesis', 'TU Wien (Weber)', 'group IV', 'Si nanosheet 15 nm', 'Al', 'FG', 0.22, 0.069,
         'read at V_G = +-5 V; off-point Ea 0.605 eV'),
        ('[59]', 'Liu X. 2020 ACS Nano (before anneal)', 'Feng (Case Western/UF)', 'TMD', 'MoTe2 few-layer', 'Au', 'FG', 0.70, 0.20,
         'read in the off state at V_G = +-10 V, 293-355 K; sum 0.90 eV both before and after anneal'),
        ('[59]', 'Liu X. 2020 ACS Nano (after anneal)', 'Feng (Case Western/UF)', 'TMD', 'MoTe2 few-layer', 'Au', 'FG', 0.34, 0.56,
         'as above'),
        ('-', 'Kamalakar 2015 Small', 'Dash (Chalmers)', 'BP', 'BP ~5 nm', 'TiO2/Co', 'FG', 0.20, 0.05,
         'values at fixed V_G; tunnel contacts'),
        ('[41]', 'Das 2014 Nano Lett', 'Roelofs (Argonne)', 'BP', 'BP 1L', 'Ni', 'SEC', 0.35, 0.63,
         'only through a secondary source; sum is the authors\' transport gap by construction'),
        ('-', 'Wang Z. 2018 NPG Asia Mater', 'Dong (Aarhus)', 'TMD', 'WSe2 1-12L', 'Ti/Au', 'SEC', None, None,
         'figure only'),
        ('[52]', 'Wang C.-H. 2018 (Ni, Ag, Ti, Er)', 'Pop (Stanford)', 'BP', 'BP few nm', 'Ni, Ag, Ti, Er', 'SEC', None, None,
         'figure only; text: n and p values close for Ti, Ni, Ag')]:
    add(ref=ref, study=study, group=grp, fam=fam, mat=mat, contact=c, method=meth, phin=pn, php=pp, gap=None,
        note=why, fb='not reported')
add(ref='[55]', study='Fuchsberger 2025 Solid-State Electron', group='TU Wien (Weber)', fam='group IV',
    mat='Si nanosheet (SOI reference)', contact='Al', method='NB', phin=None, php=None, gap=[1.10, 1.12],
    fb='fail', dVFB='1.1 V at V_D = 2 V (1.1-2.5 V over V_D = +-1, +-2 V)',
    note='flat-band voltages for both carriers from a 2D thermionic model; no barrier values')


def mid(x):
    if x is None:
        return None
    return (x[0] + x[1]) / 2 if isinstance(x, (tuple, list)) else x


def classify(d, lo=0.10, hi=0.20):
    a = abs(d)
    if a <= lo + 1e-9:
        return 'pass'
    if a <= hi + 1e-9:
        return 'borderline'
    return 'fail short' if d < 0 else 'fail over'


rows = []
for p in P:
    pn, pp = mid(p['phin']), mid(p['php'])
    if 'sums' in p:
        s = mid(p['sums'])
    elif pn is not None and pp is not None:
        s = pn + pp
    else:
        s = None
    tested = p['method'] in ('AK', 'AX', 'FIT') and s is not None and p['gap'] is not None
    r = dict(ref=p['ref'], study=p['study'], group=p['group'], family=p['fam'], channel=p['mat'],
             contact=p['contact'], method=p['method'], phi_n=p['phin'], phi_p=p['php'],
             sum=None if s is None else round(s, 3), gap=p['gap'], fb=p['fb'], dVFB=p['dVFB'],
             confidence=p['conf'], note=p['note'])
    if tested:
        g0, g1 = p['gap']
        d = s - g0 if s < g0 else (s - g1 if s > g1 else 0.0)
        r['delta'] = round(d, 3)
        r['verdict'] = classify(d)
        r['verdict_tight'] = classify(d, 0.05, 0.15)
        r['verdict_loose'] = classify(d, 0.15, 0.25)
        big = max(pn, pp)
        r['larger_below_half_gap'] = big < g0 / 2 - 0.05
        r['larger_reading'] = round(big, 3)
        r['smaller_reading'] = round(min(pn, pp), 3)
    else:
        r['delta'] = None
        r['verdict'] = 'not tested'
        r['larger_below_half_gap'] = None
    rows.append(r)

json.dump(rows, open(os.path.join(HERE, 'audit_db.json'), 'w'), indent=1, default=str)
with open(os.path.join(HERE, 'audit_db.csv'), 'w', newline='') as f:
    keys = ['ref', 'study', 'group', 'family', 'channel', 'contact', 'method', 'phi_n', 'phi_p', 'sum', 'gap',
            'delta', 'verdict', 'verdict_tight', 'verdict_loose', 'larger_below_half_gap', 'fb', 'dVFB',
            'confidence', 'note']
    w = csv.DictWriter(f, fieldnames=keys, extrasaction='ignore')
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k) for k in keys})

# ---- statistics -------------------------------------------------------------------
out = []
T = [r for r in rows if r['verdict'] != 'not tested']
out.append(f'tested pairs {len(T)}; studies {len(set(r["ref"] for r in T))} (by reference); groups {len(set(r["group"] for r in T))}')


def count(rs, key='verdict'):
    c = {}
    for r in rs:
        c[r[key]] = c.get(r[key], 0) + 1
    return c


out.append('ALL tested: ' + str(count(T)))
for m in ['AK', 'AX', 'FIT']:
    rs = [r for r in T if r['method'] == m]
    out.append(f'method {m}: n={len(rs)} ' + str(count(rs)) + ' deltas ' + str(sorted(r['delta'] for r in rs)))
akx = [r for r in T if r['method'] in ('AK', 'AX')]
fit = [r for r in T if r['method'] == 'FIT']
out.append('ARRHENIUS (AK+AX): ' + str(count(akx)))
out.append('FIT: ' + str(count(fit)))
for fam in ['group IV', 'TMD', 'other 2D', 'CNT', 'BP']:
    rs = [r for r in T if r['family'] == fam]
    out.append(f'family {fam}: n={len(rs)} ' + str(count(rs)))
# by study
by = {}
for r in T:
    by.setdefault((r['ref'], r['study']), []).append(r)
out.append('BY STUDY:')
sv = {}
for k, rs in by.items():
    c = count(rs)
    meth = sorted(set(r['method'] for r in rs))
    if all(v.startswith('fail') for v in c if True) and all(r['verdict'].startswith('fail') for r in rs):
        s = 'all fail'
    elif all(r['verdict'] == 'pass' for r in rs):
        s = 'all pass'
    else:
        s = 'mixed'
    sv[k] = (s, meth)
    out.append(f'  {k[0]} {k[1]}: {len(rs)} pairs {meth} {c} -> {s}; group {rs[0]["group"]}')
out.append('study verdicts: ' + str({v: sum(1 for x in sv.values() if x[0] == v) for v in set(x[0] for x in sv.values())}))
out.append('studies with Arrhenius pairs: ' + str(sum(1 for k, v in sv.items() if set(v[1]) & {'AK', 'AX'})) +
           ' of which all fail: ' + str(sum(1 for k, v in sv.items() if set(v[1]) & {'AK', 'AX'} and v[0] == 'all fail')))
grp_fail = set(r['group'] for r in akx if r['verdict'].startswith('fail'))
out.append('independent groups with failing Arrhenius pairs: ' + str(len(grp_fail)) + ' ' + str(sorted(grp_fail)))
# sensitivity
for key in ['verdict_tight', 'verdict_loose']:
    out.append(f'{key}: ALL ' + str(count(T, key)) + ' | ARR ' + str(count(akx, key)) + ' | FIT ' + str(count(fit, key)))
# low barriers
fails = [r for r in T if r['verdict'].startswith('fail short')]
passes = [r for r in T if r['verdict'] == 'pass']
out.append('fail-short pairs: smaller reading median %.3f, range %.3f-%.3f; larger reading median %.3f range %.3f-%.3f' % (
    st.median(r['smaller_reading'] for r in fails), min(r['smaller_reading'] for r in fails),
    max(r['smaller_reading'] for r in fails), st.median(r['larger_reading'] for r in fails),
    min(r['larger_reading'] for r in fails), max(r['larger_reading'] for r in fails)))
out.append('pass pairs: smaller median %.3f range %.3f-%.3f; larger median %.3f range %.3f-%.3f' % (
    st.median(r['smaller_reading'] for r in passes), min(r['smaller_reading'] for r in passes),
    max(r['smaller_reading'] for r in passes), st.median(r['larger_reading'] for r in passes),
    min(r['larger_reading'] for r in passes), max(r['larger_reading'] for r in passes)))
out.append('fail-short with smaller reading < 0.1 eV: %d of %d; pass with smaller < 0.1: %d of %d' % (
    sum(r['smaller_reading'] < 0.1 for r in fails), len(fails), sum(r['smaller_reading'] < 0.1 for r in passes), len(passes)))
out.append('larger reading below Eg/2-0.05 (impossible for two barriers): %d of %d tested; among fail-short %d of %d; '
           'among pass %d' % (sum(bool(r['larger_below_half_gap']) for r in T), len(T),
                              sum(bool(r['larger_below_half_gap']) for r in fails), len(fails),
                              sum(bool(r['larger_below_half_gap']) for r in passes)))
fo = [r for r in T if r['verdict'] == 'fail over']
out.append('fail-over pairs: %d, all fits: %s; deltas %s' % (len(fo), all(r['method'] == 'FIT' for r in fo),
                                                            sorted(r['delta'] for r in fo)))
# flat band
out.append('FLAT BAND: ' + str(count(rows, 'fb')))
open(os.path.join(HERE, 'audit_stats.txt'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
print()
import sys
for r in T:
    print(f"{r['ref']:5s} {r['study'][:28]:28s} {r['channel'][:24]:24s} {r['contact'][:14]:14s} {r['method']:3s} "
          f"sum {r['sum']:.3f} gap {r['gap']} d {r['delta']:+.3f} {r['verdict']:11s} big<Eg/2 {r['larger_below_half_gap']}")
