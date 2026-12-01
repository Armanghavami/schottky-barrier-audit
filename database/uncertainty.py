# uncertainty.py (30 Nov 2026): per-verdict uncertainty for every tested pair of audit_db.json.
# sigma of each reading: 0.02 eV if stated in the text or a table (confidence 'high'), 0.03 eV if read from a figure or
# a secondary statement ('medium'), 0.05 eV for coarse figure reads ('low'); where a value is a range over devices, its
# half-width is added in quadrature. The gap range enters as an interval (Delta = distance from it) plus 0.02 eV for the
# scatter of its edges (0.03 eV for black phosphorus, whose gap comes from the optical formula).
# Output: sigma of Delta, the margin of the verdict to the nearest threshold (0.1 pass / 0.2 fail) in units of sigma,
# the probability that the verdict class would change (Gaussian), and for pairs that fall short, the reduction of the
# local gap at the interface that would be needed to pass (|Delta| - 0.1) and its share of the channel gap.
import json, math, csv
from statistics import median
SIG={'high':0.02,'medium':0.03,'low':0.05}
def val(x):
    if isinstance(x,(list,tuple)): return 0.5*(x[0]+x[1]), 0.5*abs(x[1]-x[0])
    return x, 0.0
def Phi(z): return 0.5*(1+math.erf(z/math.sqrt(2)))
rows=[]
for r in json.load(open('audit_db.json')):
    if r['method'] not in ('AK','AX','FIT'): continue
    s0=SIG[r.get('confidence','medium')]
    vn,hn=val(r['phi_n']); vp,hp=val(r['phi_p'])
    sg=0.03 if 'BP' in r['channel'] else 0.02
    sig=math.sqrt(s0**2+hn**2+s0**2+hp**2+sg**2)
    d=r['delta']; a=abs(d)
    cls='pass' if a<=0.1 else ('borderline' if a<=0.2 else 'fail')
    # probability that the true |Delta| lies in each class (Delta ~ N(d, sig), folded)
    def pin(lo,hi):  # P(lo<|X|<=hi)
        return (Phi((hi-d)/sig)-Phi((lo-d)/sig))+(Phi((-lo-d)/sig)-Phi((-hi-d)/sig))
    p_pass=pin(0,0.1); p_bord=pin(0.1,0.2); p_fail=1-p_pass-p_bord
    keep={'pass':p_pass,'borderline':p_bord,'fail':p_fail}[cls]
    margin=(a-0.2)/sig if cls=='fail' else ((0.1-a)/sig if cls=='pass' else min(a-0.1,0.2-a)/sig)
    gmid=0.5*(r['gap'][0]+r['gap'][1])
    need=a-0.1 if (d<0 and cls!='pass') else None
    rows.append(dict(ref=r['ref'],channel=r['channel'],contact=r['contact'],method=r['method'],delta=d,sigma=round(sig,3),
                     verdict=r['verdict'],margin_sigma=round(margin,1),p_verdict_class=round(keep,3),
                     gap_reduction_needed=None if need is None else round(need,2),
                     gap_reduction_share=None if need is None else round(need/gmid,2)))
with open('audit_uncertainty.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
json.dump(rows,open('audit_uncertainty.json','w'),indent=1)
ar=[x for x in rows if x['method'] in ('AK','AX')]; fi=[x for x in rows if x['method']=='FIT']
fs=[x for x in ar if x['verdict']=='fail short']
print(f"Arrhenius pairs: {len(ar)}; fail short {len(fs)}; sigma {min(x['sigma'] for x in ar):.3f}-{max(x['sigma'] for x in ar):.3f} eV")
print(f"  fail-short margins beyond the 0.2 eV fail line: {min(x['margin_sigma'] for x in fs)}-{max(x['margin_sigma'] for x in fs)} sigma (median {median(x['margin_sigma'] for x in fs)})")
print(f"  probability each fail-short verdict holds: min {min(x['p_verdict_class'] for x in fs):.3f}")
print(f"  local-gap reduction needed to pass: {min(x['gap_reduction_needed'] for x in fs)}-{max(x['gap_reduction_needed'] for x in fs)} eV = {min(x['gap_reduction_share'] for x in fs)}-{max(x['gap_reduction_share'] for x in fs)} of the gap")
for x in sorted(fs,key=lambda x:x['margin_sigma']): print('   ',x['ref'],x['channel'][:20],x['contact'][:12],x['delta'],'sig',x['sigma'],'margin',x['margin_sigma'],'P',x['p_verdict_class'],'need',x['gap_reduction_needed'],x['gap_reduction_share'])
print(f"Fitted pairs: {len(fi)}; verdict-class probability median {median(x['p_verdict_class'] for x in fi):.2f}, min {min(x['p_verdict_class'] for x in fi):.2f}")
for x in fi: 
    if x['p_verdict_class']<0.8: print('   uncertain:',x['ref'],x['channel'][:20],x['contact'][:10],x['delta'],x['verdict'],'sig',x['sigma'],'P',x['p_verdict_class'])
# expected counts
import collections
exp=collections.Counter()
for x in fi:
    pass
