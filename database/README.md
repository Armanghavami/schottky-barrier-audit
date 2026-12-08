# Audit database

Pipeline, in the order the files were made:

1. `groupIV.json`, `tmd.json`, `bp_cnt_other.json`: every paper screened in the first search, kept or rejected, with the reason.
2. `merge_audit.py` → `audit_db.json` / `audit_db.csv` / `audit_stats.txt`: first extraction (version 1).
3. `blind/`: protocol written before the second extraction (`protocol.md`), the blind extraction (`blind_extraction.json`),
   `compare_blind.py` → `blind_agreement.json`, notes (`NOTES_blind.md`).
4. `merge_blind.py` → `audit_db_v2.json` / `audit_stats_v2.txt`: adds the pairs found only by the blind extraction.
5. `blind/search_log.md`, `blind/expansion_pairs.json`: the expansion search (about 1,340 candidate records).
6. `merge_expansion.py` → `audit_db_v3.json` / `audit_stats_v3.txt`: the 57 tested gated pairs.
7. `uncertainty.py` → `audit_uncertainty.json/.csv`: per-verdict sigma, probability and the interface-gap reduction a
   failing pair would need (run on version 1; `merge_expansion.py` repeats the probability count for version 3).
8. `merge_controls.py` → **`audit_db_v4.json`: the database used in version 13 of both papers.** It adds the positive
   control (11 pairs from ungated Schottky diodes with thick depletion walls) and two ungated contacts whose wall is
   thinned by heavy doping (field `wall_class`: `gated`, `diode`, `doped`; field `year`). The fourth search behind them
   (about 300 further records) is in `controls_1208/` with its screening logs.

Each record holds: reference and study, group, family, channel, contact, method (`AK`/`AX` activation energy at the
kink, `FIT` model fit, others recorded but not tested), the two readings, their sum, the gap range, the verdict
(`pass`, `borderline`, `fail short`, `fail over`, `not tested`) with tight and loose variants, and the source location.
