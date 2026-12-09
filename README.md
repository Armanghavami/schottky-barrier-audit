# When is an activation energy a Schottky barrier? A band-gap test for published barrier pairs

Arman Ghavami, 2026 · Preprint, doi: [10.5281/zenodo.24976619](https://doi.org/10.5281/zenodo.24976619)

*Keywords: Schottky barrier height, activation energy, Arrhenius extraction, flat band, band gap sum, nanowire transistor, Al/Ge, 2D semiconductors, carbon nanotubes, tunnelling, reconfigurable FET (RFET), Schottky barrier FET*

Schottky barriers in nanowire and 2D transistors are usually read from Arrhenius plots: the current is measured at
several temperatures, and the activation energy at the gate voltage taken as flat band is reported as the barrier.
At one metal contact, the electron and hole barriers must add up to the band gap of the channel. That gives every
published electron–hole pair a check that needs no device model. This repository holds the audit of every such pair
we could find, the papers that report it, and everything needed to rerun each number.

## Start here

| | |
| --- | --- |
| **[Short version (6 pages)](paper/Ghavami_2026_activation_energy_Schottky_barrier_short.pdf)** | For reading quickly: the finding, the rule, the audit with its positive control, and the measurements that would settle the open case. Start here. |
| **[Full paper (47 pages)](paper/Ghavami_2026_activation_energy_Schottky_barrier.pdf)** | The complete paper: all derivations, every audited pair and control pair, the validation against exact quantum transport and the full Al/Ge analysis. |
| [Pair calculator](web/barrier-pair-check.html) | A one-page calculator for the barrier sum. Download the file and open it in a browser. |
| [Follow-up paper](https://github.com/Armanghavami/rfet-half-band-gap-ceiling) | *Half a Band Gap*: what the band-gap sum means for the drive of doping-free reconfigurable transistors (separate repository). |

## Main results

- **57 electron–hole pairs from 16 studies and 13 research groups** were tested against the band gap.
- **Activation energies fail.** Of the 25 pairs read from Arrhenius plots, 24 fall 0.29–0.98 eV short of the gap,
  in 10 of the 11 studies that report such pairs.
- **Tunnelling fits mostly pass.** Of the 32 pairs from transfer-curve fits that include tunnelling, 23 pass,
  4 are borderline and 5 overshoot (all on thin black phosphorus).
- **Thick walls pass (positive control).** 11 pairs from classic Schottky diodes (10 studies, 1981–2026), whose
  depletion wall is too thick to tunnel through, pass the same test: 10 pass, 1 borderline, none short. Two contacts
  whose wall is thinned by heavy doping fall 0.19 and about 0.5 eV short.
- **No dependence on device generation.** The failing activation-energy pairs come from devices published in every
  year from 2015 to 2025.
- **The extraction is repeatable.** A second, blind extraction from the papers alone agrees within 0.02 eV on all 43
  shared records, and 40 of 43 verdicts agree.
- **A closed-form rule says when a reading stops being the barrier.** The larger barrier of an ambipolar pair is read
  past the crossover of the two carriers. Eq. (12) of the full paper (Eq. (3) of the short version) gives the shortfall and agrees with exact Schrödinger
  transport within 15 meV in 90 % of 1,280 cases.
- **Gate-thinned tunnelling explains only part of it.** Run forward from each published geometry with nothing
  fitted, the rule explains the whole shortfall only behind a sub-nanometre equivalent oxide, 19–69 % of it in
  nanowires and under 15 % on flakes behind thick SiO₂.

Our recommendation: report such values as effective activation energies unless the pair passes the barrier sum.

## What is in this repository

| Folder | Contents |
| --- | --- |
| [`paper/`](paper/) | The full paper and its short version (PDF); LaTeX source of the short version in `paper/source/` |
| [`database/`](database/) | The audit database. `audit_db_v4.json` (version 3 plus the control pairs) is the version used in both papers; see its README |
| [`database/blind/`](database/blind/) | The extraction protocol (fixed before the second extraction), the blind extraction, the comparison and the search log |
| [`data/`](data/) | Activation energies and transfer curves of the Al/Ge devices, digitised from the published figures |
| [`sbdiag/`](sbdiag/) | Python package that runs the checks on any reported pair, with tests |
| [`tool/`](tool/) | Single-file version of the same checks (full paper, Appendix G) |
| [`validation/`](validation/) | Exact quantum transport, the 1,280-case sweep, model kink readings, 2D electrostatics and the positive control |
| [`forward/`](forward/) | The forward test from device geometry (full paper Appendix I, short version Section 5) |
| [`figures/`](figures/) | The audit figures (short version Figs. 1–2), the regime map (full paper Fig. 2), and their scripts |
| [`web/`](web/) | The one-page pair calculator |

## Check a pair yourself

```
pip install numpy scipy
python3 tool/sbdiag.py tool/examples/al_ge_device3_profile.json
```

Each example file shows the input format: the two readings, the gate voltages at which they were read, the band
gap and, where known, the gate geometry. The script returns the barrier sum against the gap, the shortfall the rule
predicts, and "cannot determine" where the data do not decide.

## Reproduce the papers

Python 3.9 or later with `numpy` and `scipy`, plus `matplotlib` for the figures and `pytest` for the tests.

```
pip install numpy scipy matplotlib pytest

# audit counts (full paper Section 3, short version Section 4)
cd database && python3 merge_audit.py && python3 merge_blind.py && python3 merge_expansion.py && cd ..
cat database/audit_stats_v3.txt          # 57 tested, 25 Arrhenius (24 fail short), 32 fitted
cd database && python3 merge_controls.py audit_db_v3.json audit_db_v4.json && cd ..   # adds the 13 control pairs

# figures
python3 figures/fig_v13.py database/audit_db_v4.json figures   # short version, Figs. 1-2 (needs LaTeX)
python3 figures/fig_regime.py            # full paper, Fig. 2

# tests of the diagnostic package
cd sbdiag && python3 -m pytest -q && cd ..

# validation and forward test (run from inside each folder)
cd validation && python3 posctrl.py && python3 tableE2.py && python3 invert_alge.py && cd ..
cd forward && python3 rule2d_check.py && python3 niu_sens.py && cd ..
```

The long runs (`validation/sweep.py`, `validation/ambi_qm.py`, `validation/nw2d_pb.py`, `forward/contact2d.py`)
take minutes to hours on one machine; their outputs are included as JSON next to each script.

## How pairs are counted

A pair is one contact type on one channel (material and thickness or diameter) in one study. A pair passes if its
sum lies within 0.1 eV of the gap range, is borderline up to 0.2 eV, and fails beyond that. Groups are counted by
principal investigator, so devices from one group at two institutions count once. The full protocol is in
[`database/blind/protocol.md`](database/blind/protocol.md).

## Corrections

If you are an author of an audited study and a value is misread, please open an issue with the correct value and
where it appears in your paper. Corrections will be credited and the counts updated.

## Citation

```
@misc{Ghavami2026barrier,
  author       = {Arman Ghavami},
  title        = {When is an activation energy a Schottky barrier? A band-gap test for published barrier pairs},
  year         = {2026},
  doi          = {10.5281/zenodo.24976619},
  howpublished = {\url{https://github.com/Armanghavami/schottky-barrier-audit}},
  note         = {Preprint, version 13, with a short version}
}
```

Please also cite the original studies whose values you use. Citation metadata is in [`CITATION.cff`](CITATION.cff).

## Licence

Code: MIT ([`LICENSE`](LICENSE)). Database, digitised data, figures and papers: CC BY 4.0
([`LICENSE-DATA.md`](LICENSE-DATA.md)).
