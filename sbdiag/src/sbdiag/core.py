#!/usr/bin/env python3
"""sbdiag.py: diagnostic for electron-hole Schottky-barrier pairs read from gated (ambipolar) transistors.

Usage:  python3 sbdiag.py device.json [more.json ...]

It applies the checks of the paper "When is an activation energy a Schottky barrier?":
  1. barrier sum      phi_n + phi_p = Eg (within stated uncertainties and confinement)
  2. one flat band    V_FB,n = V_FB,p. This tests whether both kinks are flat bands, NOT whether the values are right:
                      in an ambipolar device the larger barrier is read past the crossover, so its kink lies away from
                      flat band even when its reading is right (positive control, v10/posctrl.py). The spacing is used
                      as the band bending for step 5.
  3. off-point bound  Ea at the current minimum <= max(phi_n, phi_p, Eg/2) + 2 kT
  4. detectors        Ea trend faster than 1.2 alpha; reading within 10x of the current minimum; curved Arrhenius plot
  5. tunnelling correction of the suspect reading with Eq. (12): phi = Ea + kT g(Theta, D) (+ drain factor),
     scanned over the screening length when it is not known, with an explicit "cannot determine" outcome.
Step 5 also accepts a general spike profile ("profile": {"z_nm": [...], "u": [...]}, u = 0 at the interface and 1 in
the channel; or several profiles "u": [[...], ...] with "weights", e.g. the radii of a wire from tool/profile_nw.py) and then uses the WKB Tolman mean through that profile instead of Eq. (12).
It reports three quantities separately: the effective activation energy (what was measured), the model-inferred
barrier (Eq. 12, with its assumptions), and whether a physical interface barrier can be claimed.
Input fields (JSON; null or missing = unknown): see examples/*.json. Energies in eV, voltages in V, lengths in nm.
"""
import json, sys, math
import numpy as np
from .gexact import g as gfun
kB=8.617333e-5; hbar=1.054571817e-34; m0=9.1093837e-31; q=1.602176634e-19
def ell(m,T): return hbar/math.sqrt(8*m*m0*kB*T*q)*1e9
def lam_gaa(d,tox,eps_s,eps_ox): return math.sqrt((2*eps_s*d**2*math.log(1+2*tox/d)+eps_ox*d**2)/(16*eps_ox))   # Eq. (8)
def corrected(Ea,dpsi,lam,m,T,VD):
    kT=kB*T; Th=ell(m,T)*dpsi/(kT*lam); D=dpsi/kT
    drain=VD/(math.exp(VD/kT)-1) if VD else 0.0
    return Ea+kT*gfun(Th,D)+drain, Th, D
def deficit_profile(dpsi,zz,uu,m,Ts,VD,weights=None):
    """phi - Ea for a spike Ec(z) = phi - dpsi*u(z) (u: 0 at the interface, 1 in the channel), WKB transmission,
    Boltzmann tail, ln(I/T) reading over the temperatures Ts. Independent of phi. uu may be a list of profiles (for
    example at several radii of a wire) with weights (for example their areas); their transmissions are summed."""
    zz=np.asarray(zz,float); U=np.atleast_2d(np.asarray(uu,float))
    w=np.ones(len(U)) if weights is None else np.asarray(weights,float)
    zf=np.linspace(zz[0],zz[-1],4000); E=np.linspace(1e-5,dpsi+40*kB*max(Ts),3000)   # E from the channel band
    Cn=2*m0*q/hbar**2*1e-18; dz=np.diff(zf); Tr=np.zeros_like(E)
    for wk,uk in zip(w,U):
        V=dpsi*(1-np.interp(zf,zz,uk)); Vm=0.5*(V[1:]+V[:-1])
        kap=np.sqrt(np.clip(Cn*m*(Vm[None,:]-E[:,None]),0,None)); t=np.exp(-2*(kap*dz[None,:]).sum(1)); t[E>=V.max()]=1.0
        Tr+=wk*t
    y=[]
    for T in Ts:
        kT=kB*T; y.append(math.log(np.trapezoid(Tr*np.exp(-E/kT),E)*(1-math.exp(-VD/kT) if VD else 1.0)/T))
    Ea_rel=-np.polyfit(1/(kB*np.asarray(Ts,float)),np.array(y),1)[0]
    return dpsi-Ea_rel
def run(p):
    out=[]; say=out.append
    name=p.get('name','device'); say(f"=== {name} ===")
    T=p.get('T_mean_K') or (1/np.mean(1/np.array(p['T_window_K'])) if p.get('T_window_K') else 345.0); kT=kB*T
    Eg=p.get('Eg'); dEg=p.get('Eg_unc',0.05); conf=p.get('confinement_eV',0.0)
    pn=p.get('phi_n'); pp=p.get('phi_p'); dphi=p.get('phi_unc',0.02)
    alpha=p.get('alpha')
    if alpha is None and p.get('swing_mV_dec'): alpha=kB*p.get('swing_T_K',300)*math.log(10)/(p['swing_mV_dec']*1e-3)
    vn=p.get('VFB_n'); vp=p.get('VFB_p'); VD=p.get('VD',0.0)
    verdict={}
    # 1 barrier sum
    if None not in (Eg,pn,pp):
        s=pn+pp; tol=dEg+math.sqrt(2)*dphi+conf+2*kT; short=Eg+conf-s
        ok=abs(short)<=tol; verdict['sum']='consistent' if ok else 'INCONSISTENT'
        sig=math.sqrt(dEg**2+2*dphi**2)
        say(f"1 Barrier sum: {pn:.3f} + {pp:.3f} = {s:.3f} eV vs Eg {Eg:.3f}{' + confinement '+format(conf,'.3f') if conf else ''}: "
            f"{'short' if short>0 else 'over'} by {abs(short):.3f} eV (tolerance {tol:.3f}; {abs(short)/sig:.1f} sigma) -> {verdict['sum']}")
        if short>tol: say(f"   to pass, the gap at the interface would have to be {short-tol:.2f} eV ({(short-tol)/Eg:.0%}) smaller than the channel gap;"
                          " check for reacted, alloyed or metallised interface layers before using the channel gap")
    else: verdict['sum']='not testable'; say("1 Barrier sum: not testable (need Eg, phi_n, phi_p)")
    # 2 one flat band
    if None not in (vn,vp):
        dv=vn-vp
        if alpha:
            allow=max((Eg-pn-pp),0)/alpha if None not in (Eg,pn,pp) else None
            if abs(dv)*alpha<=2*kT: verdict['flatband']='consistent'
            elif allow is not None and abs(dv)>allow+2*kT/alpha: verdict['flatband']='kinks are not both flat bands'
            else: verdict['flatband']='kinks are not both flat bands (spacing within the face-value allowance)'
            say(f"2 One flat band: V_FB,n - V_FB,p = {dv:+.2f} V (= {abs(dv)*alpha:.3f} eV of band movement at alpha {alpha:.3f} eV/V); "
                f"face-value allowance {allow if allow is None else round(allow,2)} V -> {verdict['flatband']}")
            if verdict['flatband']!='consistent':
                say("   (this says the larger reading was taken away from flat band, which step 5 corrects for; it does not by itself"
                    " show that a value is wrong: model devices with correct readings also have spaced kinks)")
        else:
            verdict['flatband']='kinks are not both flat bands (alpha unknown)' if abs(dv)>0.2 else 'consistent'
            say(f"2 One flat band: spacing {dv:+.2f} V, gate coupling unknown -> {verdict['flatband']}")
    else: verdict['flatband']='not testable'; say("2 One flat band: not testable (flat-band voltages not reported)")
    # 3 off point
    emin=p.get('Ea_min')
    if emin is not None and None not in (Eg,pn,pp):
        B=max(pn,pp,Eg/2); ok=emin<=B+2*kT; verdict['offpoint']='consistent' if ok else 'INCONSISTENT'
        say(f"3 Off-point bound: Ea(min) {emin:.3f} vs bound {B:.3f} (+2kT) -> {verdict['offpoint']}"+('' if ok else ': the pair cannot carry the off current alone'))
    else: verdict['offpoint']='not testable'; say("3 Off-point bound: not testable")
    # 4 detectors
    flags=[]
    for c,sl in (p.get('trend_slope_eV_per_V') or {}).items():
        if alpha and sl>1.2*alpha: flags.append(f"{c}-branch Ea falls at {sl/alpha:.1f} alpha before its kink (faster than the band can move)")
    for c,r in (p.get('I_reading_over_min') or {}).items():
        if r<10: flags.append(f"{c}-branch reading taken within {r:g}x of the current minimum (a parallel path can enter)")
    cv=p.get('arrhenius_curvature')
    if cv and cv.get('c') is not None and cv.get('se'):
        if abs(cv['c'])>3*cv['se']: flags.append(f"Arrhenius plot curved: c = {cv['c']:.3f} eV^2 ({abs(cv['c'])/cv['se']:.0f} SE), more than one crossing energy")
    say("4 Detectors: "+("; ".join(flags) if flags else "none triggered (or data not given)"))
    # 5 which reading is suspect and its correction
    say("5 Tunnelling correction (Eq. 12):")
    if None in (pn,pp,vn,vp) or not alpha:
        say("   cannot apply: needs both readings, both kink voltages and the gate coupling"); verdict['physical']='not evaluated'
    else:
        # Rule: the smaller physical barrier is read at the true flat band, the larger one past the crossover.
        # If the kinks are spaced the "right" way (V_FB,n > V_FB,p), either reading could be the one taken at true flat
        # band, so both hypotheses are evaluated unless the smaller barrier is known independently ("smaller_known").
        known=p.get('smaller_known')
        hyps=[known] if known in ('n','p') else ['p','n']
        if (vn-vp)<=0: say("   the kinks are not spaced past each other (V_FB,n <= V_FB,p): the rule does not identify a suspect reading")
        lams=p.get('lambda_nm')
        if lams is None: lams=[1.5,40.0]; lam_note='unknown, scanned 1.5-40 nm'
        elif isinstance(lams,(int,float)): lams=[lams,lams]; lam_note=f'{lams[0]} nm'
        else: lam_note=f'{lams[0]}-{lams[1]} nm'
        grid=np.geomspace(lams[0],lams[1],25) if lams[1]>lams[0] else [lams[0]]
        if p.get('geometry'):
            G=p['geometry']; lg=lam_gaa(G['d'],G['tox'],G.get('eps_s',12),G.get('eps_ox',3.9))
            say(f"   surrounding-gate natural length for the stated geometry: {lg:.1f} nm (two-dimensional electrostatics of the junction give an effective length 0.7-1.1 times this; for a better estimate pass a profile from profile_nw.py)")
        pathflag=any('parallel path' in f for f in flags) or any('curved' in f for f in flags)
        results=[]
        for sm in hyps:
            sus='n' if sm=='p' else 'p'
            Ea=pn if sus=='n' else pp; other=pp if sus=='n' else pn; m=p.get('m_e',0.2) if sus=='n' else p.get('m_h',0.3)
            dpsi=alpha*max(vn-vp,0.0)
            vals=[corrected(Ea,dpsi,L,m,T,VD) for L in grid]; phis=[v[0] for v in vals]; lo,hi=min(phis),max(phis)
            tag='(smaller barrier known independently)' if known else '(hypothesis)'
            say(f"   if phi_{sm} is the smaller barrier {tag}: phi_{sus} = {Ea:.3f} was read {dpsi:.3f} eV of band bending past flat band;")
            say(f"      screening length {lam_note}: model-inferred phi_{sus} = {lo:.3f}-{hi:.3f} eV")
            if Eg is not None:
                target=Eg+conf-other
                hit=[L for L,v in zip(grid,vals) if abs(v[0]-target)<=dphi+dEg]
                if hit: say(f"      consistent with the sum (target {target:.3f} eV) for lambda {hit[0]:.1f}-{hit[-1]:.1f} nm")
                else: say(f"      no screening length in the range reaches the sum (target {target:.3f} eV): tunnelling alone cannot explain the shortfall; a parallel path or a wrong smaller value is needed")
            if any(v[2]>0 and v[1]**2/v[2]>0.03 for v in vals): say("      note: Theta^2/D > 0.03 in part of the range, where the result depends on the spike shape (Eq. 12 assumes an exponential spike)")
            if p.get('profile'):
                pr=p['profile']; Tw=p.get('T_window_K') or [T]
                Tw=list(np.linspace(Tw[0],Tw[-1],6)) if len(Tw)==2 else Tw
                dl=deficit_profile(dpsi,pr['z_nm'],pr['u'],m,Tw,VD,pr.get('weights'))
                say(f"      with the supplied spike profile (general WKB form): model-inferred phi_{sus} = {Ea+dl:.3f} eV"
                    f" (deficit {dl:.3f} eV at {dpsi:.3f} eV of band bending)")
            results.append((sus,lo,hi))
        if pathflag: say("   a parallel path may enter the reading: Eq. (12) corrects for tunnelling only, so the physical barrier is NOT identifiable from this reading")
        if pathflag or not known or any(hi-lo>0.10 for _,lo,hi in results):
            verdict['physical']='cannot determine'+(' (screening length unknown)' if any(hi-lo>0.10 for _,lo,hi in results) else '')+(' (parallel path possible)' if pathflag else '')+('' if known else ' (which barrier is smaller is not known independently)')
        else:
            sus,lo,hi=results[0]; verdict['physical']=f'phi_{sus} = {lo:.2f}-{hi:.2f} eV (model-inferred: exponential spike, WKB, no leakage)'
    # summary
    ok=verdict.get('sum')=='consistent' and not flags and verdict.get('offpoint')!='INCONSISTENT'
    say("Summary:")
    say(f"   effective activation energies: phi_n reading {pn}, phi_p reading {pp} (what was measured)")
    say(f"   model-inferred barrier for the suspect reading: {verdict.get('physical','n/a')}")
    if ok: say("   physical interface barriers: the pair passes the barrier sum and shows none of the signs (as far as the data given allow);"
               " it is consistent with two interface barriers, not shown to be (a photoemission threshold would confirm)."
               + ("" if verdict.get('flatband') in ('consistent','not testable') else " Its kinks are not both flat bands, so the larger value was read past flat band; check Theta with step 5."))
    else: say("   physical interface barriers: NOT established. Report the values as effective activation energies, not as two interface barriers, until an independent measurement (internal photoemission at flat band, or the dependence on spike thickness) fixes the barrier.")
    return "\n".join(out)
if __name__=="__main__":
    for f in sys.argv[1:]:
        print(run(json.load(open(f)))); print()
