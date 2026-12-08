"""Usage: python3 merge_controls.py audit_db_v3.json audit_db_v4.json
Audit database v4: v3 (57 tested gated pairs) + thick-wall diode controls + doping-thinned contacts (8 Dec 2026 sweep)."""
import json, sys
V3, OUT = sys.argv[1], sys.argv[2]
v3 = json.load(open(V3))
YEAR = {'[1]':2025,'[40]':2024,'[37]':2023,'[38]':2022,'[39]':2023,'[46]':2019,'[47]':2019,'[50]':2018,'[51]':2025,
        '[53]':2017,'[54]':2022,'[16]':2015,'[43]':2017,'[52]':2018,'[63]':2025,'[64]':2016}
for r in v3:
    r['wall_class'] = 'gated'
    y = YEAR.get(r['ref'])
    if 'Jeon et al. Nano Le' in r['study']: y = 2015
    if 'Jeon et al. ESSDERC' in r['study']: y = 2017
    if 'Knoch' in r['study']: y = 2015
    r['year'] = y
def verdict(s, g):
    lo, hi = g
    d = s - hi if s > hi else (s - lo if s < lo else 0.0)
    a = abs(d)
    v = 'pass' if a <= 0.1 + 1e-9 else 'borderline' if a <= 0.2 + 1e-9 else ('fail short' if d < 0 else 'fail over')
    return round(d, 3), v
NEW = [
 # key, study, ref-key, year, channel, contact, method, phi_n, phi_p, gap range, class, T, source
 ('tu1981','Tu 1981 APL 38, 626','tu1981',1981,'Si','rare-earth disilicides (Dy, Er, Ho, Gd, Y)','I-V',0.4,0.7,[1.11,1.12],'diode','RT','abstract, "about"'),
 ('duboz1989','Duboz 1989 APL 55, 84','duboz1989',1989,'Si(111)','epitaxial ErSi1.7','p: I-V + IPE; n: C-V + optical (low T)',0.28,0.74,[1.12,1.17],'diode','RT (p) / low T (n)','abstract'),
 ('tsaur1990a','Tsaur 1990 APL 57, 1111','tsaur1990',1990,'Si(100)','PtSi','I-V at 77 K',0.914,0.197,[1.16,1.17],'diode','77 K','abstract'),
 ('tsaur1990b','Tsaur 1990 APL 57, 1111 (H2-annealed)','tsaur1990',1990,'Si(100)','PtSi, H2-annealed','I-V at 77 K',0.927,0.184,[1.16,1.17],'diode','77 K','abstract (stated 0.013 eV shifts)'),
 ('erlesand1994','Erlesand 1994 Phys. Scr. T54, 300','erlesand1994',1994,'Si','FeSi','I-V-T and C-V, extrapolated to 0 K',0.68,0.40,[1.16,1.17],'diode','0 K extrap.','abstract'),
 ('jun2011ref','Jun 2011 JNN 11, 7339 (reference)','jun2011',2011,'Si','NiSi','I-V-T, thermionic emission',0.68,0.43,[1.11,1.12],'diode','RT','abstract'),
 ('iyota2011','Iyota 2011 APL 98, 192108','iyota2011',2011,'Ge','TiN (~1 nm interlayer)','diode I-V',0.18,0.50,[0.66,0.67],'diode','RT','abstract'),
 ('graham2012','Graham 2012 JAP 111, 124511','graham2012',2012,'Si','pyrolytic carbon','diode I-V',0.46,0.66,[1.11,1.12],'diode','RT','abstract'),
 ('mohammed2012','Mohammed 2012 NRL 7, 302','mohammed2012',2012,'Si','graphene','J-V fit, thermionic emission',[0.52,0.67],[0.61,0.73],[1.11,1.12],'diode','RT','full text (device ranges)'),
 ('durcan2014','Durcan 2014 JAP 116, 023705','durcan2014',2014,'Si(001)','W (interfacial silicide)','BEEM / BHEM',0.71,0.47,[1.16,1.17],'diode','80 K','abstract'),
 ('maeda2026','Maeda 2026 JJAP 65, 228002','maeda2026',2026,'Ge','ICO:H oxide','C-V, temperature dependent',0.263,0.471,[0.73,0.74],'diode','80 K','abstract'),
 ('hutin2008','Hutin 2008 ECS Trans. 16, 755','hutin2008',2008,'Ge (GeOI, n+/p+)','Ti-based','contact resistance, tunneling regime',0.32,0.15,[0.66,0.67],'doped','RT','abstract'),
 ('jun2011sb','Jun 2011 JNN 11, 7339 (Sb segregated)','jun2011',2011,'Si','NiSi + Sb segregation','I-V-T, thermionic emission',[0.0,0.1],0.53,[1.11,1.12],'doped','RT','abstract'),
]
def mid(x): return sum(x)/2 if isinstance(x, list) else x
out = list(v3)
for k, st, ref, y, ch, ct, m, pn, pp, g, cl, T, src in NEW:
    s = round(mid(pn) + mid(pp), 3)
    d, v = verdict(s, g)
    out.append(dict(ref=ref, key=k, study=st, year=y, family='control' if cl=='diode' else 'doped contact', wall_class=cl,
        channel=ch, contact=ct, method=m, phi_n=pn, phi_p=pp, sum=s, gap=g, delta=d, verdict=v, T=T, source=src))
json.dump(out, open(OUT, 'w'), indent=1)
from collections import Counter
for cl in ('diode','doped'):
    rs=[r for r in out if r.get('wall_class')==cl]; print(cl, len(rs), Counter(r['verdict'] for r in rs), [ (r['key'],r['delta']) for r in rs])
