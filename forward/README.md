# Forward test from device geometry

Full paper Appendix I; short version Section 5 and Table 2.

- `forward_wires.py`, `forward_2d.py`: predicted kink readings and shortfalls for the failing devices with published gate stacks.
- `niu_sens.py`: sensitivity of the 2D Te prediction to mass, permittivity, thickness and oxide.
- `contact2d.py`: self-consistent model of a top-contacted flake with a back gate (run as
  `python3 contact2d.py '{"tb":6,"tox":285,"phin":0.75}' out.json`); its runs are the `scan_*.json` and `pin_*.json` files.
- `analyse_scans.py`, `rule2d_check.py`: the planar natural length against the full model (within 0.1 eV).
- `analyse_pin.py`: the pinning-factor check (low barriers are not reliable in this model, so pinning factors were not recomputed).
- `alge_gap_light.py`: what a thin spike would need at the Al/Ge contact (Appendix I.3).
