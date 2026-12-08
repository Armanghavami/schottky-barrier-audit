# Group-IV expansion search log (gated SB devices + diode control set)

Written 2026-12-08. Scope: electron + hole Schottky barrier pairs for the same contact on the same channel in group-IV (Si, Ge, SiGe) devices, plus a separate control set of large-area diodes (control=true). Values in groupIV_pairs.json. Pairs already in audit_db_v3.json were not re-added. Delta/verdict NOT computed here (left to the audit step, as in the previous expansion run). Only published values; no unpublished TU Wien data.

## Result summary

- New pairs: 17 (groupIV_pairs.json)
  - gated / hybrid: 2 (Lousberg 2006 ESSDERC, PtSi on bulk Si: hole barrier from a gated SB-pFET simulation fit, electron barrier from a diode on the same well; 2 well dopings)
  - ungated but thin-wall (degenerate doping or dopant segregation): 2 (Hutin 2008 GeOI Ti contacts; Jun 2011 NiSi with Sb segregation)
  - diode controls (control=true): 13 pairs from 11 studies
- No new fully gated pair (same gated device class for both carriers with numbers) could be extracted: the candidates found were either already in the audit, report only one carrier, give only Ea(VG) maps without an e/h assignment, quote literature barrier values, or were behind blocked hosts.

## Access notes (this run)

- Reachable: api.openalex.org, Europe PMC REST (search, fullTextXML, supplementaryFiles; intermittent 503/timeouts), export.arxiv.org/arxiv.org, repositum.tuwien.at (curl; handle page gives bitstream link), zenodo.org API.
- Via WebFetch only: orbi.uliege.be, eprints.soton.ac.uk, osti.gov, scholarsarchive.library.albany.edu (record only), escholarship.org PDFs, nms.eng.cam.ac.uk, nemanich.physics.asu.edu, dspace.mit.edu, tud.qucosa.de record pages (not attachments), imm.cnr.it.
- Blocked: api.unpaywall.org (proxy 403), api.semanticscholar.org (proxy 403), all curl to non-whitelisted hosts (mdpi, escholarship, ntu, rwth, juser, hal, iop, wiley, ieee); WebFetch blocked by Anubis on fis.tu-dresden.de, mediatum.ub.tum.de (Weber PhD thesis), tel.archives-ouvertes.fr (Hutin PhD thesis); robots_disallowed on juser.fz-juelich.de, etd.ohiolink.edu (Che PhD thesis), urn.kb.se (KTH); client_error on tud.qucosa.de attachments (Beister, Pregl, Baldauf), dr.ntu.edu.sg bitstreams, ieeexplore PDFs, albany PDF; MDPI PDFs returned binary via WebFetch.

## Queries run

### OpenAlex (title/abstract search, first page of up to 100, abstracts reconstructed and screened with a regex for >=2 eV values + both carrier terms + group-IV term)
- Schottky barrier height electrons holes silicon nanowire transistor
- Schottky barrier height electrons holes germanium nanowire transistor
- reconfigurable field effect transistor Schottky barrier height
- reconfigurable transistor germanium nanowire
- reconfigurable transistor SiGe nanosheet
- ambipolar Schottky barrier MOSFET silicon-on-insulator barrier height electrons holes
- NiSi2 silicon nanowire Schottky barrier height activation energy
- Al Ge nanowire heterostructure Schottky barrier
- Al Si nanowire heterostructure Schottky barrier height
- Cu3Ge germanium nanowire
- dopant segregation Schottky barrier MOSFET effective barrier height
- germanium-on-insulator Schottky barrier MOSFET NiGe
- ErSi PtSi Schottky barrier MOSFET barrier height
- Schottky barrier height n-type and p-type germanium Fermi level pinning
- Schottky barrier heights n-type and p-type silicon sum band gap
- Schottky barrier n-type p-type SiGe germanosilicide
- nickel germanide Schottky barrier height n-Ge p-Ge
- Fermi level depinning germanium interlayer Schottky n-type p-type
- ambipolar germanium nanowire field effect transistor
- PtSi Schottky barrier height p-type silicon n-type silicon
- multi-gate reconfigurable transistor silicon germanium
- Schottky barrier field effect transistor temperature dependence barrier height holes electrons silicon
- Schottky barrier heights on n-type and p-type silicon temperature dependence
- Schottky barrier heights on n- and p-type Si sum equals band gap
- silicide Schottky barrier n-type and p-type silicon
- Schottky barrier n- and p-type germanium
- metal germanium Schottky barrier height p-type n-type ohmic pinning
- Schottky barrier height Si1-xGex n-type p-type
- germanosilicide Schottky barrier height SiGe
- ErSi2 Schottky barrier height p-type n-type silicon
- YbSi2 Schottky barrier height silicon
- NiGe Schottky barrier p-Ge n-Ge
- PtSi Schottky barrier height temperature n-type p-type
- NiSi2 epitaxial Schottky barrier n-type p-type silicon type A type B
- Al germanium Schottky barrier n-type p-type
- copper germanide Schottky contact germanium
- internal photoemission Schottky barrier n-type p-type silicon silicide
- Fermi level pinning germanium thin insulator Schottky barrier holes electrons
- Schottky barrier height NiSi n-Si p-Si sulfur segregation
- barrier height for holes and electrons Schottky contact germanium
- Schottky barrier SiGe n-type and p-type platinum
- Schottky contacts germanium tin GeSn n-type p-type barrier
- Temperature dependent switching behaviour of nickel silicided undoped silicon nanowire devices
- Khan Georgiev silicidation top-down silicon nanowires reconfigurable
- Schottky barrier height NiSi2 Si nanowire reconfigurable temperature
- Colli silicon nanowire Schottky
- germanium nanowire Schottky barrier height holes electrons temperature dependent
- Reconfigurable germanium transistors
- polarity control germanium nanowire individually gated nanojunctions
- ambipolar Schottky barrier thin film transistor effective barrier height NiSi poly-Si
- Schottky barrier height electrons holes FinFET silicide ambipolar temperature
- Ge Schottky barrier MOSFET ambipolar activation energy NiGe GeOI
- Aboelfotoh Schottky barrier n-type p-type silicon; Aboelfotoh germanium Schottky barrier
- Schottky barrier heights n- and p-type Si(100) temperature dependence band gap
- Schottky-barrier height p-type silicon n-type silicon sum equal band gap
- temperature dependence of Schottky barrier heights on silicon Werner Guttler
- NiSi2 Si(111) Schottky barrier height p-type type A type B
- Schottky barrier on n-type and p-type Ge(100) metal
- Thanailakis metal germanium Schottky barriers
- Fermi-level pinning charge neutrality level germanium Dimoulas
- germanium Schottky barrier Ge3N4 interlayer n-type p-type
- Fermi level depinning germanium silicon nitride Kobayashi Saraswat
- Schottky barrier height Si1-xGex n-type p-type platinum silicide germanosilicide strained
- Schottky barrier height on strained SiGe n- and p-type
- Ti Schottky barrier SiGe n-type p-type band gap
- erbium germanide Schottky barrier height n-type p-type germanium
- PtGe Schottky barrier height Ge n-type p-type
- hole barrier height electron barrier height germanide germanium diode
- Schottky barrier GeSn n-type p-type metal
- Schottky barrier height YbSi2 n-Si p-Si
- IrSi PtSi p-type silicon n-type silicon barrier height internal photoemission
- Schottky barrier inhomogeneity n-type p-type silicon same metal
- Schottky barrier silicon carbon Si1-yCy n-type p-type
- barrier heights n- and p-type silicon respectively eV silicide Schottky diode
- barrier height n-type p-type Si(111) epitaxial silicide eV respectively
- Schottky barrier heights on n-Ge and p-Ge respectively eV
- electron and hole Schottky barrier heights germanium capacitance-voltage
- electron and hole barrier heights silicon Schottky photoemission n-type p-type respectively
- Schottky barrier height n-SiGe p-SiGe respectively
- metal/Ge contact hole barrier electron barrier measured both p-Ge n-Ge interlayer
- Schottky contacts n-type and p-type Si1-xGex barrier heights composition dependence
- Schottky barrier heights p-type and n-type silicon nickel monosilicide
- dopant segregation Schottky diode n-type p-type silicide barrier height both
- title look-ups: Ohmic contact formation on n-type Ge (Lieten); Fermi-level depinning metal/Ge (Kobayashi/Nishi/Saraswat); Fermi-level pinning and charge neutrality level in germanium; Evidence for strong Fermi-level pinning ... metal/germanium; Investigating the origin of FLP in Ge ... MgO; NiGe S segregation; PtGe/Ge(100) SBH (Ikeda); Effect of atomically controlled interfaces ... Fe3Si; Hamaya Fe3Si Ge; rare-earth germanide; Hydrogen annealing of PtSi-Si; Liehr NiSi2 microstructure; Ohdomari silicides; Nishimura ultra-thin insulating film; Ge3N4 Lieten; ErSi 0.8/0.28; YbSi; Pt silicide on SiGe
- author/institution listings: TU Wien (ror 04d836q62) "Schottky nanowire" 2010-2026 (100 of 153); Y. M. Georgiev (HZDR, A5015521533) 2014-2026; A. Fuchsberger (A5056078883) all works

### Europe PMC (OPEN_ACCESS:y)
- (BODY:"Schottky barrier") AND (BODY:"activation energy" OR BODY:Arrhenius) AND (TITLE: Ge/Si/SiGe) AND (TITLE: nanowire/transistor/nanosheet/reconfigurable)
- ABSTRACT:reconfigurable AND transistor AND (silicon OR germanium OR SiGe)
- BODY:"barrier height" AND "n-type" AND "p-type" AND TITLE:(germanium/Ge/silicon/SiGe) AND TITLE:(Schottky/contact)
- (hole-barrier phrases) AND (electron-barrier phrases) AND (silicide/germanide/NiSi/NiGe/Al-Ge/Al-Si)
- BODY:"Schottky barrier" AND TITLE:(germanium/Ge) AND n-type AND p-type AND "barrier height"
- BODY:"Schottky barrier" AND TITLE:(SiGe/silicon-germanium)
- DOI look-ups for nano12040628, app9173462, ac7dae, admt.202100647, 1.5126088, aelm.201901244

### arXiv API
- abs:"Schottky" AND (germanium OR silicon) AND nanowire AND barrier
- abs:"Schottky barrier" AND (silicide OR germanide)
- abs:reconfigurable AND transistor AND (silicon OR germanium OR SiGe)
- abs:"Schottky barrier" AND MOSFET AND (silicon OR SOI)
- abs:"Schottky barrier" AND germanium AND (n-type OR p-type OR pinning)
- au:LaBella; abs:"ballistic hole emission"; au:Pacheco_Sanchez; au:Roemer AND Schottky; au:Kloes AND Schottky; au:Knoch AND Schottky; au:Weber_W AND nanowire

### WebSearch (mode standard)
- "reconfigurable" SiGe nanosheet multi-gate transistor Advanced Materials Technologies 2024 Schottky barrier height electrons holes
- ambipolar Schottky barrier silicon nanowire transistor NiSi "effective barrier height" electrons holes temperature-dependent gate voltage
- germanium nanowire Schottky barrier transistor "barrier height" holes electrons Arrhenius ambipolar Ni2Ge OR NiGe OR Cu3Ge nanowire heterostructure
- tud.qucosa.de Dissertation rekonfigurierbare Nanodraht Transistoren Schottky Barriere Hoehe Elektronen Loecher Heinzig OR Trommer OR Simon OR Baldauf
- repositum.tuwien.at Fuchsberger "Schottky barrier field-effect transistor platform with variable Ge content on SOI"
- Che Pelz ambipolar BEEM back-gated silicon-on-insulator Au/Si Cu/Si n-Schottky barrier p-Schottky barrier height eV sum
- site:nature.com Schottky barrier transistor silicon OR germanium nanowire "barrier height" electrons holes temperature-dependent ambipolar silicide
- Calvet Snyder PtSi Schottky barrier MOSFET electron barrier hole barrier extracted temperature dependent ambipolar leakage
- germanium-on-insulator Schottky barrier MOSFET NiGe effective Schottky barrier height electrons holes ambipolar temperature measurement
- thesis pdf ambipolar silicon nanowire NiSi Schottky barrier "barrier height for electrons" "barrier height for holes" activation energy flat band
- Schottky diodes n-type and p-type silicon same silicide barrier heights sum equals band gap NiSi CoSi2 TiSi2 measured I-V C-V internal photoemission
- "Schottky barrier" Si1-xGex "n-type" "p-type" barrier height sum bandgap metal contacts strained SiGe Pt Ti Ni measurement

Totals: ~95 OpenAlex queries/look-ups (about 4,600 records harvested, regex-screened), 9 Europe PMC queries, 14 arXiv queries, 12 WebSearch queries.

## Screened candidates (one line each)

### Included (see groupIV_pairs.json)
- Lousberg et al., ESSDERC 2006 (IMEC), PtSi on bulk Si, orbi.uliege copy: INCLUDED, 2 hybrid pairs (phi_n diode Norde 0.87/0.82 eV; phi_p SB-pFET MEDICI fit 0.24/0.19 eV at 1e16/2e17 well).
- Hutin et al., ECS Trans. 2008, 10.1149/1.2986835 (CEA-LETI, GeOI Ti contacts): INCLUDED as ungated thin-wall pair from abstract (e 0.32, h 0.15 eV from contact resistance).
- Jun et al., JNN 2011, 10.1166/jnn.2011.4851 (ETRI, NiSi +/- Sb segregation): INCLUDED, 1 control (0.68/0.43) + 1 thin-wall DS pair (<0.1/0.53), abstract.
- Norde, APL 1981, 10.1063/1.92201: INCLUDED control (n ~0.4 estimated, p ~0.7), low confidence.
- Tu et al., APL 1981, 10.1063/1.92457: INCLUDED control (~0.4/~0.7, RE disilicides).
- Duboz et al., APL 1989, 10.1063/1.102392: INCLUDED control (ErSi: n 0.28 low T C-V/optical, p 0.74 I-V/IPE).
- Erlesand & Ostling, Phys. Scr. 1994, 10.1088/0031-8949/1994/t54/072: INCLUDED control (FeSi 0.68/0.40 at 0 K).
- Graham et al., APL 2012, 10.1063/1.4725429: INCLUDED control (pyrolytic C/Si 0.46/0.66).
- Durcan et al., APL 2014, 10.1063/1.4889851: INCLUDED control (W/Si BEEM/BHEM 0.71/0.47 at 80 K).
- Tsaur et al., APL 1990, 10.1063/1.103507: INCLUDED control, 2 pairs (PtSi 0.914/0.197 at 77 K; H2-annealed 0.927/0.184).
- Mohammed et al., NRL 2012, PMC3512491: INCLUDED control (graphene/Si n 0.52-0.67, p 0.61-0.73; full text).
- Maeda, JJAP 2026, 10.35848/1347-4065/aec300: INCLUDED control (ICO:H/Ge C-V, e 0.263, h 0.471 at 80 K).
- Iyota et al., APL 2011, 10.1063/1.3590711: INCLUDED control (TiN/Ge with ~1 nm interlayer, n 0.18, p 0.50).
- Lim et al., ECS Meet. Abstr. 2014, 10.1149/ma2014-02/35/1801: INCLUDED control, low confidence (Al/Se-treated Ge, Richardson: n 0.15, p 0.33).

### Excluded after reading (full text or abstract)
- Beyer et al., Adv. Mater. Technol. 2024, 10.1002/admt.202401391 (SiGe nanosheet, multiple independent gates, NaMLab/TU Dresden): abstract gives only 'pinning about 200 meV above the valence band' (one carrier, from TCAD/analysis); full text NOT ACCESSED (Wiley; fis.tu-dresden Anubis).
- Jeon et al., IEEE JEDS 2025, 10.1109/JEDS.2025.3547860 (NiSi2/Si NW array, NaMLab/TU Wien; repositum): Ea(Vg) in Fig. 3 only, y-axis clipped at 0.10 eV, no kink/flat-band value; quoted 0.66/0.46 eV are literature. Excluded (figure-only, no readable pair).
- Fuchsberger et al., Solid-State Electron. 230, 109221 (2025), sse.2025.109221 (Al-Si-SiGe SBFET on SOI, 0/33/50/75% Ge; repositum): Fig. 4 eSBH(VG) only; no e/h assignment (off-state Ea at VG=0: ~0.55, 0.44, 0.36, 0.26 eV read off figure). Not a pair. The SOI reference of this paper is already in audit_db_v3 (NB).
- Fuchsberger et al., Solid-State Electron. 2025, sse.2024.109055 (Ge on SOI / sSOI RFETs; repositum): Ea maps only, no numbers.
- Fuchsberger et al., IEEE JEDS 2025/2026 cryogenic UTB SiGeSn (repositum 224648): hole-side max ~300 meV only, unipolar p. Excluded.
- Fuchsberger et al., JEDS 2024 run-time reconfigurable Ge FET (repositum 195124): Ea map, 'range of 600 meV and above' qualitative. Excluded.
- Fuchsberger TED 2025 x2, LED 2025, LED 2026, AMT 2025, TED 2024, PhD thesis 2026 (repositum 216349, 219676, 218461, 228712, 225406, 206505, 228310): no e+h barrier pair in text (Ea maps; thesis gives only qualitative/negative Ea).
- Wind et al., IEEE TED 2024 (repositum 193276): no barrier values.
- Knaller 2026, Krajiczek 2026, Eysin 2026, Popp 2026, Stipkovich 2026, Bartmann 2020 TU Wien theses (repositum): no measured e+h barrier pair.
- Lutzer PhD thesis TU Wien 2016 (RhGe/n-Ge, SB-MOSFETs on Si(111)): electron barrier only (0.53-0.59 eV).
- Kral et al., Nano Lett. 2015, PMC4498448 (Al/Ge NW): single barrier 361 meV (ungated Arrhenius). Excluded.
- Ghosh et al., ACS AMI 2023, PMC10472425 + SI (hBN-passivated Si NW RFET, HZDR): no barrier values (main text not re-fetched: EPMC timeout; SI read).
- Khan et al., Langmuir 2021 (zenodo 5821047 manuscript + SI): no barrier values.
- Min et al., Nanomaterials 2022, PMC8875420 (ambipolar poly-Si TFT, NiSi): literature values only.
- Lin et al., Materials 2015, PMC5458906 (NiSiGe on SiGe): n only (0.63 eV).
- Zheng et al., Sci. Rep. 2016, PMC4848504 (Pt nanoparticles, Ti/p-Si): p only.
- Husain et al., MSSP 2008 (soton eprint): Ni, NiGe on n-Ge only; hole 0.14 eV inferred from Eg. Excluded.
- Li X. V. et al., MEE 2009 (soton eprint): n-Ge only.
- Husain et al., IEEE TED 2009, 10.1109/ted.2008.2011724: hole barrier inferred (0.66-0.52). Excluded.
- Li Z. et al., ICSICT 2012 (NiGe As implant): electron barrier inferred from measured hole barrier. Excluded.
- Yamamoto et al., JJAP 2012 (TiN/Ge): electron barrier inferred ('implying'). Excluded.
- Gao et al., IWJT 2007: different germanides for n (Er3Ge4) and p (PtGe2/NiGe). Excluded (different contacts).
- Han et al., JVST 1988, 10.1116/1.584426: metal unspecified, n at RT (0.54) and p at 77 K (0.09). Excluded (no single contact/temperature pair); full text not accessed (AIP).
- Kasahara et al., PRB 2011, arXiv 1108.3669 (Fe3Si/Ge(111)): p 0.18-0.20 eV measured; n 0.46 eV quoted from the group's earlier paper (Yamane APL 2010, 10.1063/1.3368701, not accessed). Excluded (cross-study) - candidate if Yamane 2010 full text is obtained.
- Pitale et al., MSSP 2021, arXiv 2011.13618 (Al/high-purity Ge): single barrier. Excluded.
- Balsano et al., arXiv 1411.0014 (Au, Au/Ag on n-Si BEEM): n only.
- Durcan et al., arXiv 1503.04836 (W/n-Si time evolution): n only.
- Balsano, Matsubayashi, LaBella, AIP Adv. 2013, 10.1063/1.4831756 (Cu, Ag, Au on n- and p-Si, BEEM/BHEM): sums reported to match Si gap but no numbers in abstract/OSTI record; full text NOT ACCESSED (AIP; Albany thesis PDF client_error). High-priority.
- Che & Pelz, APL 2010, 10.1063/1.3453866 (ambipolar BEEM on back-gated SOI, Au/Si and Cu/Si): sums within 15 meV, numbers not in abstract; OSU thesis robots-blocked. High-priority (gated-SOI BEEM).
- Tsoukalas et al., APL 2024 (PtSi SB-MOSFET on near-intrinsic Si, inspirehep copy): hole 0.17 eV only. Excluded.
- Colli et al., pss(b) 2007 (Cambridge copy): hole barriers only (Ti 0.08, Ni 0.55 quoted). Excluded.
- Yang L., PhD thesis UC Irvine 2015 (escholarship): no barrier values. Lin Y.-C., PhD thesis UCLA 2012 (escholarship): PtSi/Si NW values are literature expectations (~0.2 h / ~0.9 e). Excluded.
- Tung, PRB 1986, 10.1103/physrevb.33.7077; Liehr PRL 1985 / JVST 1986: n-Si values only in abstracts. Excluded at abstract level.
- Aboelfotoh PRB 1989 (Ti/TiSi2) and PRB 1990 (Cu, Cu3Si) on n- and p-Si(100): abstracts state both measured, no numbers; full text NOT ACCESSED (APS). High-priority controls.
- Aboelfotoh SSE 1991 (W on n- and p-Si, T-dependence): no abstract; NOT ACCESSED.
- Zhao et al., APL 2005, 10.1063/1.1863442 (NiSi + S segregation): n values only in abstract ('increased correspondingly on p-Si'); juser copy robots-blocked. NOT ACCESSED for p numbers. High-priority (DS diode pair).
- Ku & Nemanich, Appl. Surf. Sci. 1996 (Co on SiGe, ARUPS): p only. Excluded.
- Jin et al. (MIT dspace AMMNS005, NiPtSiGe/n-SiGe): n only. Excluded.
- Drummond, OSTI 1999: model/compilation, not one study. Excluded.
- Srivastava et al., AIP Adv. 2015 (PtSi DFT): theory. Excluded. Li, Guo, Robertson Sci. Rep. 2017: theory. Excluded. Fuchs et al., JPCM 2019 (NiSi2-Si transport theory): theory. Excluded.
- Alptekin et al., EDL 2009 (PtSi + S on n-Si): n only. Larrieu et al., EDL 2009 (As-segregated RE silicides): n only. Tanaka JJAP 2010 (Pd2Si p-Si 0.29): p only. Sinha ECS 2009 (NiSiGe Al segregation): p only. Zang ECS 2007 (PtSiGe DS p-MOSFET): p only. Excluded.
- Wang D. et al., ISTDM 2014 (HfGe/n-Ge 0.60, TiN/p-Ge 0.57): different contacts for n and p. Excluded.
- Yarekha ECS 2009 (YbSi), Reckinger ECS 2011 (ErSi, arXiv 1110.5501/1110.5506/1110.5437): n only. Excluded.
- Tedesco et al., JAP 2009, arXiv 1007.5056 (CoSi2 islands C-AFM): n only. Excluded.
- Graham-group arXiv 1612.06362 (graphenic C on n-Si): n only. Excluded.
- arXiv cond-mat/0609308 (Si NW growth/electrical, Weber-era): literature values only. Excluded.
- Pea et al., ACS AMI 2019 (graphene/Ge): single barrier (p-type converted). Excluded.
- Lajaunie et al., JPD 2011, arXiv 1306.0459 (Co/n-Ge): n only. Excluded.
- Nishimura APL 2007 / Dimoulas APL 2006 / Nishimura APEX 2016 / Zhou APL 2008, 2010: n-Ge only (p-Ge ohmic). Excluded at abstract level.
- Henkel ECS 2010 (PtGe P diffusion): electron only per title/abstract. Excluded.
- Eadi et al., Sci. Rep. 2020 (NiGe/p-Ge Tb interlayer): p only. Excluded.

### Not accessed (candidates that may hold group-IV e+h pairs)
- Beister J., PhD thesis TU Dresden 2016/2018, qucosa:32748 (Si NW SBFET, voltage-dependent effective barriers for e and h on the same NW) and Beister et al., pss(c) 11, 1611 (2014), 10.1002/pssc.201400055: attachment client_error; Wiley. TOP PRIORITY.
- Pregl S., thesis TU Dresden 2014, qucosa:28755 (Si NW SBFET platform): attachment blocked.
- Baldauf T., EUROSOI-ULIS 2019 qucosa:79706 (scaling of NW SJ-RFETs): blocked.
- Weber W. M., PhD thesis TUM 2008, mediatum 654514 (Si/NiSi2 NW heterostructures): Anubis block.
- Hutin L., PhD thesis 2010, tel-01285024 (SB-MOSFETs on SOI, SiGeOI, GeOI): Anubis block.
- Urban C., PhD thesis RWTH 2010 (NiSi SB-MOSFETs with DS); Feste S., PhD thesis RWTH 2009: curl blocked.
- Chin Y. K., PhD thesis NTU 2010 (DS Schottky Si NW MOSFETs); Tan E. J., NTU thesis 2009 and EDL 2008 (NiSi GAA NW CMOS): NTU blocked.
- Zhang Z., PhD thesis KTH 2008 (silicide NW SB S/D FinFETs): robots-blocked.
- Zangaro H. A., MSc thesis USP 2022 (Schottky junctions for BESOI MOSFET): curl blocked (not tried via WebFetch).
- Vega R. A., MSc thesis RIT 2006 (Schottky FETs and Schottky CMOS): curl blocked.
- Roemer et al., IEEE JEDS 2021 (compact model fits of SB/RFET data): ieeexplore blocked.
- Trommer et al., ACS Nano 2017 (Ge NW individually gated nanojunctions); Simon et al. Ge/Si RFETs; Bockle et al. AMT 2021, AEM 2022 (Wiley pdfdirect blocked); Sistani et al. ACS Nano 2021: not accessed.
- Calvet/Snyder PtSi SB-MOSFET papers (Superlattices Microstruct. 2000, JAP 2002): not accessed.
- Kim T. et al., Nanotechnology 2022, 10.1088/1361-6528/ac7dae (reconfigurable Si NW FET operation modes): IOP blocked.
- Yamane et al., APL 2010, 10.1063/1.3368701 (Fe3Si on n- and p-Ge): AIP blocked.
- Thanailakis A. T., PhD thesis 1971 (metal-Ge barriers), Aboelfotoh series (APS/Elsevier), Werner & Guettler JAP 1993: not accessed.
