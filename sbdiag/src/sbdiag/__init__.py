"""sbdiag: is an activation energy read from a gated Schottky-barrier transistor an interface barrier?

Checks of the paper "When is an activation energy a Schottky barrier?": the barrier sum, the flat-band spacing,
the off-point bound, three detectors, and the tunnelling correction of Eq. (12) (or general-profile WKB).
"""
from .core import run, corrected, deficit_profile, lam_gaa, ell
from .gexact import g
__version__ = "0.1.0"
__all__ = ["run", "corrected", "deficit_profile", "lam_gaa", "ell", "g", "__version__"]
