# Validation of the rule

Run each script from inside this folder. Outputs are the JSON files of the same name.

- `qmt.py`: exact transfer-matrix transport; `qm_vs_wkb.py`: WKB against exact.
- `sweep.py`, `analyse_sweep.py`: the 1,280-case sweep (shapes, image force, masses).
- `gexact.py`: Eq. (12) of the full paper (Eq. 3 of the short version); `validate_eq12.py`, `validate_eq12b.py`, `mean_depth.py`, `tableE2.py`.
- `model.py`, `ambi.py`, `ambi_map.json`, `tableE1.py`, `kink_vs_eq12.py`: the kink procedure on model contacts (Appendix E).
- `ambi_qm.py`: ambipolar kink model with exact transmission; `posctrl.py`: the positive control (Section 3 of the full paper).
- `nw2d.py`, `nw2d_leff.py`: 2D Laplace of a gated wire; `pb1d.py`: 1D Poisson–Boltzmann; `nw2d_pb.py`: self-consistent 2D
  Poisson–Boltzmann with exact transport (Table F4; about 8 min per oxide on one core).
- `geom_pred.py`, `invert_alge.py`: geometry prediction and inversion of the Al/Ge readings (Section 4 of the full paper).
