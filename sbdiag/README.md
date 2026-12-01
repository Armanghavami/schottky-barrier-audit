# sbdiag

Is an activation energy read from a gated Schottky-barrier transistor an interface barrier?

`sbdiag` applies the checks of the paper *When is an activation energy a Schottky barrier?* to an electron-hole pair
of readings from an ambipolar (or reconfigurable) transistor:

1. **Barrier sum**: phi_n + phi_p must equal the band gap (within uncertainties and confinement). This is the check
   that judges values; on model devices it passes right pairs and fails wrong ones.
2. **Flat-band spacing**: whether both kinks can be flat bands (it says where a reading was taken, not whether it is right).
3. **Off-point bound**: the activation energy at the current minimum cannot exceed what the pair allows.
4. **Detectors**: trend faster than the gate coupling, reading close to the current minimum, curved Arrhenius plot.
5. **Tunnelling correction** (Eq. 12, exact WKB for an exponential spike) or general-profile WKB, with an explicit
   "cannot determine" outcome.

It reports three quantities separately: the effective activation energy (what was measured), the model-inferred
barrier (with its assumptions), and whether a physical interface barrier can be claimed.

## Install and run
```
pip install .
sbdiag examples/al_ge_device3.json examples/snse2_mos2.json
sbdiag-profile-nw --d 35 --tox 13.5 --eps_s 16 --eps_ox 9 --charge > profile.json   # wire spike profile
```
Input: one JSON file per device (see `examples/`). Energies in eV, voltages in V, lengths in nm.

## Status
Version 0.1.0, released with the paper. MIT licence (see `LICENSE` at the repository root). Eq. (12) in the code and in the companion paper is Eq. (3) of the short paper.
