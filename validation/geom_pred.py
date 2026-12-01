# geom_pred.py (30 Nov 2026): falsifiable prediction for Al/Ge devices of the same process with different gate stacks.
# lambda_eff from the 2D electrostatics (nw2d_leff.json): tox 5 nm -> ~8.5-9.5, 13.5 -> ~14-15, 20 nm or 10 nm underlap -> ~18.
# Kink readings from the ambipolar open model (WKB, Appendix E procedure) for H2 (phi_n 0.55-0.60 read past the crossover)
# and H1 (a true electron barrier of 0.27-0.32, i.e. the smaller barrier, read at its own flat band).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from ambi import Ea_curve, kink
VGs=np.round(np.arange(-4,8.01,0.1),2); out=[]
for phin in [0.30,0.55,0.60]:
    for lam in [3,8.5,14,18]:
        Ea=Ea_curve(phin,lam,0.13,VGs); vk,ek,sl=kink(VGs,Ea)
        out.append(dict(phin=phin,lam=lam,Vk=vk,reading=ek,trend_over_alpha=sl/0.13))
        print(f"phin {phin:.2f} lam {lam:5.1f}: kink {vk} V reading {ek if ek is None else round(ek,3)} trend/alpha {sl/0.13:.2f}",flush=True)
json.dump(out,open('geom_pred.json','w'),indent=1)
