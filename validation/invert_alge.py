# invert_alge.py (30 Nov 2026): quantitative re-analysis of the published Al/Ge electron readings with Eq. (12).
# Published [1] (1D analysis): devices 1, 3, 4: phi_n reading 0.283, 0.274, 0.315 eV at electron kink V_FB,n = 3.9, 3.2, 3.3 V;
# hole flat band V_FB,p = 0.2, -0.1, 1.1 V. One band diagram -> true flat band = hole flat band (holes pass every test),
# so band bending at the electron kink dpsi = alpha*(V_FB,n - V_FB,p). Then phi_n = reading + kT*g(Theta, D).
# alpha from the hole-branch swing of devices A/B (0.131-0.139 eV/V). T window 295-400 K -> kT at 345 K.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,os.path.join(HERE,'..','validation'))
from gexact import g
hbar=1.054571817e-34; m0=9.1093837e-31; q=1.602176634e-19; kB=8.617333e-5
T=345.; kT=kB*T; ell=hbar/np.sqrt(8*0.12*m0*kT*q)*1e9
dev={1:(0.283,3.9,0.2),3:(0.274,3.2,-0.1),4:(0.315,3.3,1.1)}
out={}
for alpha in [0.131,0.139]:
    for lam in [1.5,2,3,4,6,10,15,40]:
        row=[]
        for k,(Ea,vn,vp) in dev.items():
            dpsi=alpha*(vn-vp); Th=ell*dpsi/(kT*lam); D=dpsi/kT
            row.append(Ea+kT*g(Th,D))
        out[f'{alpha}_{lam}']=row
        print(f"alpha {alpha} lam {lam:4.1f}: phi_n devices 1/3/4 = "+' / '.join(f'{x:.3f}' for x in row)+f"   spread {max(row)-min(row):.3f}")
json.dump(out,open('invert_alge.json','w'),indent=1)
