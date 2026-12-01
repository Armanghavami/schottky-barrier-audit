# schottky-barrier-audit

Data and code for **"When is an activation energy a Schottky barrier? A band-gap test for published barrier pairs"**
(Arman Ghavami, 2026) and its companion paper. Both papers are in [`paper/`](paper/).

At one metal contact the electron and hole Schottky barriers must add up to the band gap of the channel. This
repository holds the audit of every published electron–hole barrier pair we could find on channels of known gap,
the rule for when an Arrhenius activation energy stops being the barrier, and the scripts behind every number and
figure of both papers.

## Main results

- **57 pairs from 16 studies (13 groups)** were tested. Of the **25 pairs read from activation energies**,
  **24 fall 0.29–0.98 eV short of the gap**, in 10 of the 11 studies that report such pairs. Of the **32 pairs from
  fits that include tunnelling**, 23 pass, 4 are borderline and 5 overshoot (all thin black phosphorus).
- A second, blind extraction agrees within 0.02 eV on all 43 shared records; 40 of 43 verdicts agree.
- The larger barrier of an ambipolar pair is read past the crossover of the two carriers. Eq. (3) of the short paper
  (Eq. 12 of the companion) gives the shortfall and agrees with exact Schrödinger transport within 15 meV in 90 % of
  1,280 cases. Run forward from the published geometry it explains the whole shortfall only behind a sub-nanometre
  equivalent oxide, 19–69 % in nanowires and under 15 % on flakes behind thick SiO2.

## Contents

| Folder | What it holds |
| --- | --- |
| `paper/` | The short paper and the companion paper (PDF) |
| `database/` | The audit database. **`audit_db_v3.json` is the final version** used in the papers; see `database/README.md` |
| `database/blind/` | The protocol (written before the second extraction), the blind extraction, its comparison and the search log of the expansion |
| `data/` | Digitised Ea(V) and transfer curves of the Al/Ge devices (Section 4 of the companion) |
| `sbdiag/` | Python package: barrier sum, off-point bound, detectors and the tunnelling correction, with tests |
| `tool/` | Single-file version of the same checks (companion, Appendix G) |
| `validation/` | Exact quantum transport, the 1,280-case sweep, model kink readings, 2D electrostatics, self-consistent Poisson–Boltzmann, the positive control |
| `forward/` | The forward test from device geometry (short paper Section 5; companion Appendix I) and the top-contact 2D model |
| `figures/` | Scripts and images of the audit figure (short paper Fig. 1) and the regime map (companion Fig. 2) |
| `web/` | `barrier-pair-check.html`, a one-page calculator for the barrier sum; open it in a browser |

## Reproduce

Python 3.9 or later with `numpy` and `scipy`; `matplotlib` for the figures and `pytest` for the tests.

```
pip install numpy scipy matplotlib pytest

# audit counts (Section 4 of the short paper, Section 3 of the companion)
cd database && python3 merge_audit.py && python3 merge_blind.py && python3 merge_expansion.py && cd ..
cat database/audit_stats_v3.txt          # 57 tested, 25 Arrhenius (24 fail short), 32 fitted

# figures
python3 figures/fig_audit.py             # short paper, Fig. 1
python3 figures/fig_regime.py            # companion, Fig. 2

# diagnostic tool and its tests
python3 tool/sbdiag.py tool/examples/al_ge_device3_profile.json
cd sbdiag && python3 -m pytest -q && cd ..

# validation and forward test (run from inside each folder)
cd validation && python3 posctrl.py && python3 tableE2.py && python3 invert_alge.py && cd ..
cd forward && python3 rule2d_check.py && python3 niu_sens.py && cd ..
```

The long runs (`validation/sweep.py`, `validation/ambi_qm.py`, `validation/nw2d_pb.py`, `forward/contact2d.py`) take
minutes to hours on one machine; their outputs are included as JSON next to each script.

## Counting rules

A *pair* is one contact type on one channel (material and thickness or diameter) in one study. A pair passes if its
sum lies within 0.1 eV of the gap range, is borderline up to 0.2 eV, and fails beyond that. Groups are counted by
principal investigator: devices from the same group at two institutions count once. The full protocol is in
`database/blind/protocol.md`.

## Use of AI tools

The author used AI tools (Claude, Anthropic) for literature search and data extraction, for writing and running the
analysis code, and for drafting and editing the text. The author directed the work and takes full responsibility
for the content. Both extractions of the database were AI-assisted.

## Licence and citation

Code: MIT (`LICENSE`). Database, digitised data, figures and papers: CC BY 4.0 (`LICENSE-DATA.md`). Please cite the
paper as given in `CITATION.cff`, and the original studies whose values you use.

Questions and corrections: please open an issue. If you are an author of one of the audited studies and a value is
misread, an issue with the correct value and its location in your paper is very welcome.
