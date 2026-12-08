# 2D / nanotube extension search log (2026-12-08)

Scope: new electron + hole barrier pairs for the SAME contact on the SAME channel in 2D-material and CNT transistors, beyond the 57 pairs / 16 studies in audit_db_v3.json and the 1339 records in search_log.md. Skip set used: search_log.md (all DOIs, arXiv ids, titles) + audit/blind/already_screened.txt (first-round list). Outputs: twoD_pairs.json (4 records).

## Summary

- New records in twoD_pairs.json: **4 records, 4 studies, 4 groups**. **None is a high-confidence testable pair.**
  - 1 full-text pair recorded as not tested (Perello 2013 thesis, Hf/SWCNT; neither barrier is a flat-band reading).
  - 3 pairs read from abstracts only, because the full text was blocked: Tamaoki 2012 (CNT), Nazarian-Firouzabadi 2025 (WSe2), Seo 2021 (MoTe2). Their method and gate stack are unknown. Treat them as leads, not data.
- No thick-wall control case (IPE or C-V with both carriers on one 2D contact) was found. The closest is Afanas'ev et al. 2020 (IPE, Al/1L MoS2): a hole-side barrier of 0.8 eV only (see log below).
- Main reason for the low yield: the open-access space (arXiv, PMC, OA repositories) had already been mined by the first two rounds. Almost every candidate in this search was either already screened or reports only one carrier. Most 2D papers that quote both barriers are in ACS, Wiley, AIP, IOP or RSC journals, and full text from those was unreachable here.

## Access this session

- Worked with curl: export.arxiv.org / arxiv.org, Europe PMC REST (often HTTP 503, needed retries), api.openalex.org (search and abstracts).
- Not reachable with curl (proxy 403): api.unpaywall.org, api.semanticscholar.org, nature.com, mdpi.com, hal.science, digital.library.unt.edu, repositories.lib.utexas.edu, research.cems.umn.edu, conservancy.umn.edu, mit.edu, theses.gla.ac.uk, par.nsf.gov, jstage.jst.go.jp, core.ac.uk.
- Worked through web text extraction (text only, so figure values cannot be read): core.ac.uk, research.cems.umn.edu, par.nsf.gov (some items), nature.com, iris.unipa.it (landing page; the PDF is restricted), iris.cnr.it, conservancy.umn.edu (landing page and one thesis PDF), mdr.nims.go.jp, doaj.org, experts.umn.edu, pure.psu.edu, lirias.kuleuven.be.
- Failed through web text extraction: pubs.aip.org (redirects to a minimal page), ietresearch.onlinelibrary.wiley.com, digital-library.theiet.org, hal.science / hal.univ-lorraine.fr (bot wall), hdl.handle.net/10356 (NTU), ieeexplore PDF, mit.edu (Peng Wu thesis), jstage PDF (robots), par.nsf.gov/10079483 (robots unreachable), mdpi PDF (binary).

## Queries run (44 total)

WebSearch (standard mode), 26 queries:
1. ambipolar WSe2 transistor "Schottky barrier height" electrons holes extracted temperature-dependent both
2. Perello "Anomalous Schottky barriers and contact band-to-band tunneling in carbon nanotube transistors" pdf
3. MoTe2 ambipolar transistor Arrhenius "Schottky barrier" "for electrons" "for holes" meV temperature-dependent flat band voltage
4. black phosphorus ambipolar transistor Schottky barrier height electrons holes temperature thickness dependent nickel contacts "flat band"
5. "Tunable Electron and Hole Injection Enabled by Atomically Thin Tunneling Layer" WSe2 Schottky barrier electrons holes meV
6. PdSe2 field-effect transistor Schottky barrier height electrons holes extracted Arrhenius "meV" ambipolar contacts temperature
7. carbon nanotube transistor "barrier height" electrons holes "graphitic carbon" Tamaoki Mizutani 400 meV 310 meV
8. Nosho Ohno Kishimoto Mizutani carbon nanotube FET contact metal work function Schottky barrier height electrons holes
9. "The effect of dielectric capping on few-layer phosphorene transistors" Schottky barrier heights electrons holes
10. Saptarshi Das Appenzeller WSe2 enhanced ambipolar indium contacts Schottky barrier electrons holes thesis Purdue
11. docs.lib.purdue.edu nanopub "WSe2 field effect transistors with enhanced ambipolar characteristics"
12. Haratipour thesis University of Minnesota black phosphorus Schottky barrier height electrons holes conservancy
13. Golani thesis University of Minnesota black arsenic transistors Schottky barrier conservancy.umn.edu
14. site:nature.com WSe2 transistor "Schottky barrier heights" "electrons and holes" temperature-dependent extracted meV contact
15. site:nature.com MoTe2 transistor Schottky barrier "electron" "hole" "meV" Arrhenius ambipolar contact both carriers
16. black phosphorus transistor "Schottky barrier" holes electrons meV temperature dependent "Arrhenius" site:nature.com OR site:ncbi.nlm.nih.gov
17. "graphitic carbon contacts" carbon nanotube field effect transistors Tamaoki pdf repository
18. "MoS2 tunneling contacts" WSe2 Nazarian-Firouzabadi Schottky barrier 43.34 meV
19. "Bias stress instability in multilayered MoTe2 field effect transistors" hole barrier 0.57 eV electron barrier 0.18 eV
20. ideals.illinois.edu thesis MoTe2 transistors Schottky barrier electrons holes Zhao Wenjuan Zhu dissertation
21. Larentis dissertation "MoTe2" reconfigurable complementary monolayer FETs Schottky barrier temperature utexas
22. Peng Wu Purdue dissertation reconfigurable WSe2 transistors Schottky barrier height electron hole Appenzeller
23. ambipolar PtSe2 OR GeAs OR SnSe OR "black arsenic phosphorus" FET Schottky barrier height holes electrons temperature dependent meV
24. "thermionic field emission" fit ambipolar 2D transistor "electron Schottky barrier" "hole Schottky barrier" both branches
25. semimetal Bi OR Sb contact WSe2 ambipolar Schottky barrier height electrons holes temperature-dependent extracted
26. dissertation pdf WSe2 ambipolar "flat band" Arrhenius "Schottky barrier height" electron branch hole branch extracted meV
plus: ambipolar ReSe2/ReS2/SnS/Te/GaTe ...; reconfigurable dual-gate WSe2 OR MoTe2 polarity gate temperature-dependent Schottky barrier ...; site:nature.com "barrier heights" "for electrons and holes" ...; site:ncbi ... ambipolar "Schottky barrier height" "Arrhenius" ... "flat-band"; Das Demarteau Roelofs "Ambipolar phosphorene field effect transistor"; CNT ambipolar "activation energy" electrons holes diameter; internal photoemission metal WSe2/MoS2/MoTe2 both carriers.

arXiv API (export.arxiv.org), about 60 field queries in 6 batches. These were the abs:/all: combinations of "Schottky barrier", "barrier height", "activation energy", ambipolar, reconfigurable, polarity, "program gate", "thermionic field emission", and "semimetal"/"van der Waals" contact, with WSe2, MoTe2, MoS2, MoSe2, WS2, PdSe2, black phosphorus/phosphorene, black arsenic, tellurium, ReSe2, SnS, InSe, GeSe and carbon nanotube. There were also author queries: au:Di_Bartolomeo, au:Appenzeller, au:Koester, au:Lodha, au:Balicas, au:Pradhan_N, au:Haratipour, au:Penumatcha and au:Golani. About 280 unique arXiv ids came back; after the skip set, about 60 PDFs were downloaded and screened automatically for sentences that combine a barrier or activation term, an eV/meV value and a carrier word. The ones with hits were read by hand.

Europe PMC REST, 4 queries. Full-text OA searches: (a) "Schottky barrier height"... "for electrons" AND "for holes" AND (2D/CNT list), 735 hits, triaged by title; (b) "Schottky barrier" AND (activation energy OR Arrhenius OR temperature-dependent) AND (ambipolar OR both carriers) AND (2D/CNT list), 171 hits, 91 not in the skip set; (c) ("electron barrier" OR ...) AND ("hole barrier" OR ...) AND (transistor OR FET), 45 hits, 30 not in the skip set; (d) DOI to PMC id look-ups. About 25 full texts were fetched (fullTextXML) and screened, plus one supplementary-file bundle (Wang J. 2019 SI).

OpenAlex, about 10 queries: work look-ups (OA locations and abstracts) for the 12 high-priority DOIs, two 100-result keyword searches (ambipolar WSe2 SBH; ambipolar MoTe2 SBH), three CNT contact-barrier searches, and three searches restricted to OA journals (IEEE JEDS, IEEE Access, Nano Research, J. Semicond., npj 2D Mater.).

## High-priority list from search_log.md: outcome

| item | outcome |
|---|---|
| Das & Appenzeller APL 2013, 10.1063/1.4820408 | NOT ACCESSED (AIP minimal page; pure.psu.edu has the abstract only). The abstract says Ni favours electrons, Pd favours holes, and the barriers come from the asymmetry of the ambipolar curves with Ni source / Pd drain. Probably different metals for n and p; no numbers seen. |
| Chow Adv Mater 2017 PdSe2, 10.1002/adma.201602969 | NOT ACCESSED (Wiley; NTU handle failed). The abstract gives no barrier values (polarity set by annealing and F4-TCNQ doping). |
| Li M. et al. ACS AEM 2023 PdSe2, 10.1021/acsaelm.3c00401 | ABSTRACT ONLY: Sc 15 meV (electron side), Ti 62 meV and Pd 93 meV (hole side). One carrier per metal, so no same-contact pair in the abstract. Full text (ACS) not accessed. |
| Haratipour BP (Koester), thesis hdl 11299/200176 | NOT ACCESSED: the conservancy landing page has no bitstream URL; curl is blocked. |
| Perello ACS Nano 2010 CNT | Full text NOT accessed, but the matching PhD thesis (Pittsburgh 2013, core.ac.uk 12214842) was read through web text extraction. Hf/CNT is RECORDED as not tested (twoD_pairs.json #1). |
| Tamaoki APL 2012, 10.1063/1.4737169 | ABSTRACT ONLY: e ~0.40 eV, h ~0.31 eV (graphitic carbon/CNT, vacuum, after anneal). Recorded as low confidence (#2). Full text not found (AIP; no Nagoya repository copy found). |
| Nazarian-Firouzabadi Adv Mater Technol 2025, 10.1002/admt.202501813 | ABSTRACT ONLY: h 43.34 meV, e 1.2 meV (Cr/1L-MoS2 tunnelling contact on few-layer WSe2). Recorded as low confidence (#3). |
| Seo Electron Lett 2021, 10.1049/ell2.12019 | ABSTRACT ONLY: h ~0.57 eV, e ~0.18 eV (multilayer MoTe2); method unknown. Recorded as low confidence (#4). IET/Wiley full text failed (client error). |
| 10.1021/acsami.7b04919 (Giannazzo, ambipolar MoS2 by O2 plasma) | EXCLUDED (abstract via IRIS UniPA; the PDF is restricted to archive managers). Barriers are conductive-AFM SBH distributions (0.2-0.3 eV pristine, 0.2-0.8 eV after plasma), not an e+h transport pair. |
| 10.1063/1.5000524 (BP, Au/Co/MgO) | EXCLUDED at abstract: only a minimum hole SBH of 37 meV. Full text not accessed (HAL bot wall). |
| 10.1063/1.4964289 (WSSe, Lodha) | EXCLUDED at abstract: electron SBH only (35 meV at 3.9 nm, 52 meV at 25.5 nm). |
| 10.1002/adfm.201600771 (MXene contacts) | EXCLUDED at abstract: hole barrier on WSe2 (~0.23 eV) and electron barrier on MoS2 (~0.19 eV), so different channels. |
| 10.1002/adfm.202006278 (Te NW, Majumdar) | EXCLUDED, full text read (arXiv 2102.03507): hole side only ("negative" or negligible barrier, Ea vs top gate); no electron barrier. |
| 10.1021/acsami.8b05549 (MoS2/WSe2 tunnelling layer, Gil-Ho Kim) | NOT ACCESSED (closed; Semantic Scholar lists no OA PDF). The abstract gives no barrier numbers (WSe2 contact barrier lowered, from T-dependence). Probably the precursor of Nazarian-Firouzabadi 2025. |

## Every candidate screened in this session (one line each)

Full text read (PDF, PMC XML, or web text extraction):
- Perello D. J., PhD thesis Pittsburgh 2013 (core.ac.uk 12214842): RECORDED, not tested (Hf/CNT 1.7 nm, e 0.55 eV extrapolated to Vg = 0, h 0.10-0.15 eV plateau for Vg < 0). Ti and Pd: holes only; Cr: electrons only.
- Golani P. et al., Nanotechnology 31, 405203 (2020), black arsenic 11 nm / Ni (10.1088/1361-6528/ab9d40): already on the first-round skip list. Arrhenius on both branches, but the values are in Fig. 3b only. The text gives just the peak of 0.14 eV at minimum conduction, which the authors set equal to Eg/2 (reverse use: Eg = 0.28 eV). Figure-only, not extractable here.
- Golani P., PhD thesis UMN 2022 (hdl 11299/261981): NOT ACCESSED (no bitstream URL). The abstract mentions a "low Schottky barrier at the Ni/BAs contact".
- Kundu S. et al., Commun. Mater. 3, 11 (2022), b-As/metal interfaces: EXCLUDED, no barrier values (only Ni diffusion activation energy).
- Yan X., Wang H., Sanchez Esqueda I., Nano Lett 2019 (10.1021/acs.nanolett.8b04308, par.nsf.gov 10095509): already on the first-round skip list. Hole barrier ~15-35 meV extracted (depends on channel length); electron barrier 0.265 eV is a model input set so that the sum is Eg = 0.3 eV. Not a measured pair. Clue: the sum is forced by construction.
- Ma R., PhD thesis UMN 2020 (phase-engineered MoTe2 FETs): EXCLUDED, hole-side SBH only in the accessible text.
- Chen H.-Y. et al., ACS AEM 2024, locally doped transferred contacts to WSe2 (mdr.nims.go.jp copy): EXCLUDED, hole side only (395 meV pristine; 260-315 meV after oxidation).
- Andrews K. et al. 2021 (par.nsf.gov 10229599): already in search_log (excluded, hole side only); re-confirmed.
- Li X. et al., ACS Nano 2023, ambipolar dual-gate WSe2 (par.nsf.gov 10426818, arXiv 2305.01790): EXCLUDED, room temperature only, no barrier values; Pt and Ni are different contacts.
- Intonti K. et al., ACS AMI 2023, ReS2 (iris.cnr.it): EXCLUDED, electron only (phi_Bn 0.091 eV at flat band, Ea 100 meV).
- Afanas'ev V. V. et al., J. Phys. Condens. Matter 32, 413002 (2020), IPE band alignment (lirias 589917): CONTROL candidate but EXCLUDED. IPE gives a 0.8 eV hole-side barrier at Al/1L MoS2 only; no electron barrier at the same metal interface.
- Huang M. et al., Nano Res. 2026, reactive PdTe2 contacts (sciopen): EXCLUDED, no SBH values.
- Origin of contact polarity at metal-2D TMD interfaces, npj 2D Mater 2022 (10.1038/s41699-022-00349-x): EXCLUDED, DFT/GW only.
- Focused He-ion irradiation of few-layer WSe2 (P. D. Rack group), Sci Rep 2016 (srep27276): EXCLUDED, no barrier values.
- Grillo A. et al., ACS AMI 2020, GeAs (PMC7997104): EXCLUDED, p-type only; E_A is a channel/contact doping barrier.
- Chang W.-H. et al., Sci Rep 2024, Bi2Te3/WSe2 vdW contacts (PMC11577051): EXCLUDED, no e+h pair.
- Huang G. et al., Nanomaterials 2025, transition metal contacts to aligned CNTs (PMC12113816): EXCLUDED, one carrier (effective SBH Ti 141 to 72 meV, Ni 129 to 67 meV, Pd 55 meV), no e/h pair.
- Yao Z. et al., Sci Rep 2018, monolayer WSe2 (PMC5869716): EXCLUDED, no barrier values.
- Li H.-M. et al., Sci Rep 2014, barrier modulation for photoresponse (PMC3918928; li2014srep, "not accessed" in search_log): now read, EXCLUDED, ideal estimate only (Ti/MoS2 0.3 eV).
- Liu J. et al., Nanoscale Res Lett 2018, MoTe2 p/n conversion (PMC6150881): EXCLUDED, ideal estimate only (1.1 eV).
- Song S. et al., Nat Commun 2023, p-type semimetal electrodes (PMC10406929): NOT ACCESSED (EPMC XML failed).
- Liu J. et al., Nanoscale Res Lett 2017, asymmetric-contact MoTe2 (PMC5700014): NOT ACCESSED (EPMC XML failed).
- Resta G. V. et al., Sci Rep 2016, WSe2 double gate (PMC4937442; resta2016 "not accessed" in search_log): now read, EXCLUDED, no barrier values.
- MBE ambipolar MoSe2, ACS Nano 2017 (PMC5492213): EXCLUDED, no barrier values.
- 2D Cd metal contacts, Nat Commun 2025 (PMC12041491): EXCLUDED, tunnel-barrier parameter only.
- WS2 nanoribbon FETs, Nano Lett 2025 (PMC11803707): EXCLUDED, no e+h barrier values.
- Independent band modulation in vdW heterostructures, Adv Sci 2018 (PMC6145257): EXCLUDED, no barrier values.
- Contacts at the Nanoscale (review, Nanomaterials 2024, PMC10893407): only the secondary quote of Liu X. 2020 (0.34/0.56 eV), which is already in the DB.
- Recent progress in contact engineering of 2D FETs (review, PMC9658022): no e+h pair values.
- Wang J. 2019 Adv Sci SI (PMC6548948, already in the DB): Table S1 checked for devices not yet in the DB. WSe2 device #4 on h-BN (Cr 81 meV, G/Cr 58 meV) has electron barriers only (hole null), so no new pair. All MoTe2 devices are already in the DB.
- Pradhan 2018 ReSe2 (arXiv 1808.03621, already in the DB): one device only (200/16 meV), no further devices.
- Mleczko 2019 (arXiv 1907.02587, already in the DB): Table 1 already captured. Leads in its refs: Pradhan 2014 alpha-MoTe2, Lin Y.-F. 2014, Nakaharai 2016, Kim C. 2017 (all already screened in round 1).
- arXiv 2307.04851 (Tunga; already in the DB): no new devices.
- arXiv 1803.04164 (sub-20 meV MoTe2; first-round skip): holes only (Ti 41.1, Cr 40.3, Au 30.3, Pd 10.2 meV).
- arXiv 1508.00300 (WSe2-metal DFT): theory, EXCLUDED.
- arXiv 1702.02322 (vdW contacts to WSe2; skip): NbSe2 p / graphene n, different contacts.
- arXiv 1912.13500, 1808.02127, 1405.5437 (skip), 1901.02148, 1901.02150, 1505.00807 (skip), 2010.14031, 1512.00038, 1412.1191 (skip), 2305.01790 (skip), cond-mat/0401243, 1211.3096 (skip), 1410.2563, 2008.09023, 2107.00444, 1905.05649 (skip), 1902.00560 (skip), 2002.05454, 2002.09785, 2301.01986, 2606.16030 (theory), cond-mat/0401200, 1310.0452, 1505.04706, 2607.00985 (skip), 2103.00096 (skip): automated and manual screen, no e+h pair.
- arXiv 2302.06491 (defect-engineered PdSe2), cond-mat/0703145 (DWNT theory), 2012.02873 (2D/2D contacts WSe2, ACS AMI 2021), 2012.13970 (cold-electron transport), 2102.02489 (WS2 In-alloy contacts), 2001.07860 (laser-induced MoTe2 phase; quotes 20-80 meV from refs), 1603.04103 (vertical BP/graphene), 1407.4597 (Allain & Kis 1L WSe2), 2212.03003 (semimetal contacts, theory), 2502.14181 (Ga2O3 tunnelling contact), 2104.05800 (simulation), 2405.09792 (strain), cond-mat/0305570, cond-mat/0501690, cond-mat/0507463 (CNT), 1401.4117 (BP FETs, Li 2014): no e+h pair.

Title/abstract triage only (OpenAlex and EPMC lists; not pursued): about 120 further records. They were reviews, photodetectors, sensors, catalysis, perovskites, simulation or DFT, monopolar devices, or had no T-dependent contact analysis. Examples: 10.1038/s41467-020-15419-1 (vertical WSe2 Schottky diodes), 10.1038/s41598-024-56455-x (multi-gated WSe2/MoS2), 10.1088/2053-1591/ab56d5 (Co-contacted p-WSe2, IOP), 10.1002/adma.201903613 (chemically tuned p/n WSe2, different doping per polarity), 10.3390/nano14050481 (PdSe2 contacts to WSe2; PMC10934761 is on the first-round skip list), JEDS 2018 polarity control of top-gated BP by Au/Ag electrodes (10.1109/jeds.2018.2817289; different metals; IEEE PDF failed), Nano Research 2026 monolayer BP vdW lamination (not opened).

## Wall-thinness clues worth noting (from screened texts)

- Perello thesis: the author attributes the "anomalous" small hole barrier on Hf/CNT to contact band-to-band tunnelling. The hole value is a plateau for Vg < 0, not a flat-band reading.
- Yan 2019 BP: the extracted hole barrier falls with channel length (30 meV at L = 500 nm, 15 meV at L = 4000 nm), so the Arrhenius reading carries a channel/series component. The electron barrier was assumed so that the sum equals Eg (circular).
- Golani 2020 b-As and Park 2020 graphite contacts (arXiv 2003.01939, round 1): the peak activation energy is used as Eg/2. This is the reverse use of the sum check (prior art), as already noted in sources.md.
- Nazarian-Firouzabadi 2025: the authors themselves describe a tunnelling interlayer contact ("efficient direct tunneling"), and the near-zero barriers (1.2 and 43 meV) are thin-wall readings.
- Mleczko 2019 (already in the DB) states that Arrhenius analysis "underestimat[es] barrier height significantly" when tunnelling contributes, and cites earlier MoTe2/Ti Arrhenius values Φp ≈ 5-130 meV and Φn ≈ 50-190 meV from refs. 23, 25, 27, 30 and 33 (all already screened).

## Not accessed, worth a library fetch

Das & Appenzeller APL 2013; Tamaoki APL 2012; Nazarian-Firouzabadi Adv Mater Technol 2025; Seo Electron Lett 2021 (OA at IET, but blocked here); Li M. ACS AEM 2023 (PdSe2; may give the second carrier per metal in the full text); Chow Adv Mater 2017; Liang JAP 2017 (BP Au/Co/MgO; the full text may give an electron barrier); Lee 10.1021/acsami.8b05549; Haratipour thesis UMN 2017; Golani thesis UMN 2022 (hdl 11299/261981); Ohno/Nosho/Mizutani Hyomen Kagaku 28, 40 (2007) on J-STAGE (CNT metal-dependent barriers vs temperature; robots-blocked here); Nosho et al., Nanotechnology 17, 3412 (2006) (Mg contacts gave ambipolar CNTFETs, so both barriers may be given); Liu X. et al. ACS Nano 2020, "Controlling polarity of MoTe2 transistors ... Schottky contact engineering" (already in the DB as Liu X. 2020); Peng Wu PhD thesis (mit.edu PDF failed); Larentis PhD thesis UT Austin (hdl 2152/68682, blocked).
