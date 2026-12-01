# Blind re-extraction: result (30 Nov 2026, ~21:20 Vienna)

Second extractor worked from the papers only (no db, no values given), following protocol.md written beforehand.
13 of 16 studies read; 3 not reachable (Jang 2022, C.-H. Wang 2018, X. Liu 2020: publisher access blocked).
Files: blind_extraction.json (67 records), compare_blind.py -> blind_agreement.json, ../db/merge_blind.py -> ../db/audit_db_v2.json.

Agreement on pairs both extractions hold (43 records over 27 database pairs):
- every value within 0.02 eV of the database value or range (median difference 0.00 eV, max 0.056 vs range midpoint)
- verdict agrees on 40 of 43; the 3 differences are single black-phosphorus devices on the pass/borderline/over
  boundary (database used device ranges). No pair moves between "fail short" and "pass".

Differences worth stating:
- Al/Ge (Behrle 2025 + thesis): the authors also give 1D Landauer readings 0.291/0.159 eV. Sum 0.45 vs gap 0.62-0.66
  -> delta -0.17 = BORDERLINE (fail under the tight rule). 3D readings fail (-0.36 paper, -0.30 thesis).
  Database range had phi_p 0.05-0.10 and missed the Landauer hole value.
- Thesis gives the Ge wire diameter as 53 nm, paper 35 nm (forward test used 35 and 20 nm; 53 nm would make
  tunnelling explain even less).
- Pacheco-Sanchez 3D activation-energy values (alternative to Landauer) also fail.

New pairs found only by the blind extractor (11, all in studies already in the audit):
- Arrhenius: Zhou WSe2 bottom contact (sum 0.30, fail); Pacheco-Sanchez re-analysis of two Si nanowire arrays
  (Jeon et al. data, sums 0.24 and 0.58 vs 1.12, both fail; 3D values fail too)
- Fits: Mleczko Ag layer series 3-17 L (7 pairs, all pass; 11 L and 17 L right at the 0.10 line); Penumatcha
  UTB-Si validation (sum 1.02 vs 1.12, pass)

Updated counts (audit_db_v2): 52 tested pairs, 14 studies.
Arrhenius 20: 19 fail short (0.29-0.98 eV), 1 pass. Fits 32: 23 pass, 4 borderline, 5 over.
Families: group IV Arr 5 fail / fit 1 pass; TMD Arr 10 fail 1 pass / fit 16 pass; Te 1 fail; CNT 3 fail; BP fits 6/4/5.
All 19 fail-short pairs have the larger reading below Eg/2 - 0.05 (none of the passing pairs do).
18 of 19 fail-short verdicts hold at P >= 0.97 (Al/Ge 0.91).

Note: the two Si nanowire arrays are Jeon et al. Nano Lett 2015 and ESSDERC 2017 (Weber group, then NaMLab Dresden),
re-analysed by Pacheco-Sanchez. The first extractor had already read the same values into its notes (0.35/0.23 and
0.15/0.10 eV) and marked them "pass to the Si/Ge family" but they were never added: an independent confirmation of the
values. Group count for failing Arrhenius pairs stays 7 (Weber group and Jimenez group already counted).
