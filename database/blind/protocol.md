# Audit protocol (written 30 Nov 2026, before the blind extraction and the expansion search)

Question: in published gated Schottky-barrier transistors (nanowire, 2D flake, nanotube, nanosheet), does a reported
electron barrier plus a reported hole barrier for the SAME contact type on the SAME channel (material and thickness)
add up to the band gap?

Unit: a "pair" = one contact type on one channel (material + thickness/diameter) in one study.

Inclusion: (1) a gated device (back, top or all-around gate); (2) both an electron and a hole barrier (or
"effective barrier"/activation energy used as barrier) reported for the same contact type and channel; (3) values
derived from temperature-dependent transport (Arrhenius / Richardson / activation-energy plot) or from a model fit
of transfer curves; (4) channel band gap known to about 0.1 eV from an independent source (bulk or optical value).
Exclusion: values only at a stated on-state gate voltage (not flat band / kink) are recorded but marked "not tested";
different contact types for n and p; theory-only papers.

Fields per pair: study (DOI/arXiv), first author, group (PI), channel material, thickness or diameter, contact
metal, gate stack (dielectric material and thickness, gate type), extraction method (Arrhenius kink/flat band,
Arrhenius at fixed gate, model fit, other), phi_n (eV), phi_p (eV), gate voltages where each was read, temperature
range, drain bias, gap used by the authors (if any), where in the paper (table/figure/text), value source (text /
table / read off figure), and a confidence note.

Verdict rule (fixed before extraction): delta = phi_n + phi_p - Eg; pass |delta| <= 0.1 eV, borderline
0.1 < |delta| <= 0.2, fail > 0.2 (fail short if negative, fail over if positive). For flakes, Eg is the transport
gap = optical gap + 0.1 eV exciton allowance.

Blindness: the second extraction (blind_extraction.json) is made by an extractor who has not seen our database
values; agreement is then measured pair by pair (same pairs found; values within 0.02 eV or the figure-reading error).

Expansion search: new studies are searched with the queries listed in search_log.md, screened by title/abstract,
then full text; every screened item is logged with a reason for inclusion or exclusion.
