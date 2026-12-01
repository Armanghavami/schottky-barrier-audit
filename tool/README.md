# sbdiag: checks for electron-hole Schottky-barrier pairs from gated transistors (single-file version of the `sbdiag` package)

Run: `python3 sbdiag.py examples/al_ge_device3.json` (needs numpy, scipy; gexact.py in the same folder).

What it does (paper Sections 2.2 and 2.4):
1. barrier sum, 2. one flat band, 3. off-point bound, 4. three detectors (Ea trend faster than 1.2 alpha,
reading within 10x of the current minimum, curved Arrhenius plot), 5. Eq. (12) tunnelling correction of the
reading taken past the other carrier's flat band, scanned over the screening length when it is unknown, for
both hypotheses about which barrier is smaller unless one is known independently.

It refuses to give a physical barrier ("cannot determine") when the screening length is unknown and the
corrected range is wider than 0.1 eV, when a detector says a parallel path can enter the reading, or when it is
not known which barrier is the smaller one. It always reports three quantities separately: the effective
activation energy (measured), the model-inferred barrier (Eq. 12 with its assumptions) and whether a physical
interface barrier can be claimed.

General profile: pass "profile" (see profile_nw.py, which solves the 2D electrostatics of a gate-all-around wire, charge-free or with --charge) to use the WKB Tolman form through the actual spike instead of Eq. (12).
The flat-band step reports where the larger reading was taken, not whether its value is right (model devices with correct readings also have spaced kinks).

Limits: exponential spike (Theta^2/D > 0.03 makes the result shape-dependent; use the general WKB form then),
WKB (exact quantum differs by up to ~0.03 eV, validation/sweep.py), no leakage, no barrier inhomogeneity.
MIT licence (see `LICENSE` at the repository root). Eq. (12) here is Eq. (3) of the short version.
