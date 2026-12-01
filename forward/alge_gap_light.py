# alge_gap_light.py (item 5, light CPU version): what would it take to make the Al/Ge electron spike thin enough for
# tunnelling to explain the published shortfall? Device 3 of Behrle 2025: phi_n read 0.274 eV, needed 0.585 eV
# (sum with phi_p 0.075 = Eg 0.66), band bending past flat band 0.433 eV (published kink spacing x alpha).
# 1) exponential spike (Eq. 12): lam needed.  2) charge-sheet / doped-layer spike (parabolic, depletion
# approximation): width W needed, and the charge density it implies; sign of charge needed. General-profile WKB from
# the released tool (deficit_profile), m_e 0.12, T 295-400 K.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, json, sys
sys.path.insert(0,os.path.join(HERE,'..','sbdiag','src'))
from sbdiag.core import deficit_profile, corrected
from scipy.optimize import brentq
eps0=8.854e-14; q=1.602e-19; es=16.0
dpsi=0.433; need=0.585-0.274; m=0.12; Ts=list(np.linspace(295,400,6))
z=np.linspace(0,80,1601)
def exp_prof(lam): return 1-np.exp(-z/lam)
def par_prof(W): return np.where(z<W,1-(1-z/W)**2,1.0)
d_exp=lambda lam: deficit_profile(dpsi,z,exp_prof(lam),m,Ts,0.0)
d_par=lambda W: deficit_profile(dpsi,z,par_prof(W),m,Ts,0.0)
out={}
out['deficit_exp_at_geometry_15.2nm']=d_exp(15.2)
lam_need=brentq(lambda L:d_exp(L)-need,1.0,15.2); out['lam_needed_nm']=lam_need
W_need=brentq(lambda W:d_par(W)-need,1.0,40.0); out['parabolic_width_needed_nm']=W_need
N=2*es*eps0*dpsi/(q*(W_need*1e-7)**2); out['volume_charge_needed_cm3']=N
F0=2*dpsi/(W_need*1e-7); out['interface_field_V_per_cm']=F0
out['equivalent_sheet_charge_cm2']=es*eps0*F0/q
# what a realistic positive charge gives: deficit for N = 1e18, 1e19 cm^-3 donors (parabolic width from N)
for Nd in [1e17,1e18,3e18,1e19,3e19]:
    W=np.sqrt(2*es*eps0*dpsi/(q*Nd))*1e7
    Wc=min(W,15.2*3)
    out[f'deficit_if_donors_{Nd:.0e}']=dict(width_nm=W,deficit_eV=d_par(min(W,79.0)))
print(json.dumps(out,indent=1))
json.dump(out,open(os.path.join(HERE,'alge_gap_light.json'),'w'),indent=1)
