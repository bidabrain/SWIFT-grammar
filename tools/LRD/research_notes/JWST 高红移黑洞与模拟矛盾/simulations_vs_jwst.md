# Cosmological simulations and semi-analytic models vs JWST high-z (z>4) black holes (2022-2026)

Verification note: every arXiv ID below marked [V] was verified in this session by fetching its arxiv.org/abs page (title + first author + date checked against the abstract). IDs marked [M] are from memory and were NOT re-fetched in this session (classic pre-2022 references only). Several requested papers could not be located; they are listed under Gaps instead of guessed.

## Q0. Per-paper catalogue (model setup and verdict)

### Takeaway
Nearly every "standard" large-volume model (EAGLE/FLARES, TNG/MillenniumTNG, ASTRID, FABLE fiducial, strict BRAHMA, CAT Eddington-limited, DELPHI pre-JWST calibration) falls short of the JWST AGN/BH population at z>5, typically by ~0.5 to >2 dex in abundance or ~1 dex in M_BH/M*. Models that match need at least one of: lenient/abundant heavy seeds (1e4-1e5 Msun in many haloes) + fast mergers, super-Eddington accretion (cap >=10-100 Edd), lower radiative efficiency, or forward-modelled selection bias.

### Cited Findings

| arXiv [status] | First author, year | Model / code | Seeding | Accretion / Edd cap | Box / resolution | JWST verdict | Modification needed |
|---|---|---|---|---|---|---|---|
| 2201.09892 [V] | Habouzit 2022 | Illustris, TNG100, TNG300, Horizon-AGN, EAGLE, SIMBA | each sim's own | each sim's own | 100-300 Mpc boxes | Sims disagree on whether z>4 BHs are over- or under-massive at fixed M*; faint quasars (L_bol 1e45-1e46) trace the whole population | Pre-JWST prediction; calls for JWST to constrain seeding/early growth |
| 2402.03626 [V] | Bhowmick 2024 | BRAHMA (IllustrisTNG-based, AREPO) | ~1e3 Msun resolved in 9 Mpc box; stochastic 1e4/1e5 descendants in 18/36 Mpc boxes, dense metal-poor gas | Bondi (TNG) | 9, 18, 36 Mpc | BHs 10-100x heavier than local M*-M_BH, "consistent with several JWST-detected AGN" | Low-mass/lenient seeding |
| 2406.14658 [V] | Bhowmick 2024 | BRAHMA | ~1e5 Msun DCBH-like seeds; LW flux 10 J21, spin, environment criteria | Bondi; growth merger-dominated | 18 Mpc | Strictest seeding falls ~10x below Pacucci+23 relation at z~4 | Only lenient seeding (drop spin+environment criteria) and <=750 Myr merger delays reproduce P23 |
| 2510.01322 [V] | Bhowmick 2025 | BRAHMA constrained-IC overdense regions | 1e4-1e5 heavy seeds w/ LW flux | Bondi; TNG feedback suppresses accretion at z>~9 | constrained ICs | TNG-like prescriptions give 1e6-1e8 Msun by z~6; can't build >~1e7 by z~9-10 (GHZ9, UHZ1, CAPERS-LRD-z9) | Super-Edd or low radiative efficiency gives 1e9 by z~6; extreme z~9-10 ratios need very short merger times or reduced AGN thermal feedback; weaker SN feedback does NOT raise M_BH/M* |
| 2606.12851 [V] | Bhowmick 2026 | BRAHMA + subgrid dynamical friction | lenient 1e4 / 1e5, strict 1e5 | Bondi | 18-72 Mpc | Lenient 1e5 seeds give overmassive (M_BH/M*>~0.01) systems with L~1e43-1e45, comparable to JWST; strict seeding does not | Lenient seeding |
| 2604.01123 [V] | Zhou 2026 | AMBRA (ASTRID volume + BRAHMA seeding) | 4e4-4e5 Msun in halos with star-forming metal-poor gas | ASTRID accretion | ASTRID-like volume (~1000x BRAHMA) | z=8 BH density >10x ASTRID over 1e5-1e7; reproduces GN-z11/CEERS-1019-like masses; ~50% of mass by z=11 from mergers | Abundant seeds + early mergers, "without requiring sustained super-Eddington" |
| 2505.20439 [V] | LaChance 2025 | ASTRID | ASTRID standard | ASTRID standard | ASTRID (large box) | 17 LRD-like objects at 5<=z<=8, all with M_BH>=10^6.8, M*>=10^9.7; fainter LRDs missing (possibly resolution) | - |
| 2512.13957 [V] | LaChance 2025 | ASTRID vs BRAHMA, mock SEDs incl. gas-enshrouded AGN | - | - | - | ASTRID LRD abundance >~2 dex below observations; BRAHMA with 100% gas-enshrouded duty cycle reaches Phi~2e-4 Mpc^-3 (close to observed), but deficit of M_BH<~1e7 LRDs | Overmassive BHs necessary but not sufficient; unrealistically high enshrouded duty cycle |
| 2609.26999 [V] | LaChance 2026 | AMBRA | AMBRA | - | - | LRD density falls too steeply z=5->8 (underproduces beyond z~6); with unresolved AGN variability becomes broadly consistent; LRD lifetimes ~3-300 Myr | Gas-enshrouded AGN needed for dim LRDs (F444W>26) |
| 2305.02335 [V] | Weller 2023 | ASTRID, TNG50 | - | - | - | Low-z (Leo I) study; states that at high z overmassive central SMBHs signal heavy seeds | - |
| 2404.02815 [V] | Wilkins 2024 | FLARES (EAGLE AGNdT9, zooms) | 1e5/h Msun in halos >1e10/h | Bondi w/ C_visc=2pi x1e2, Eddington cap, eps_r=0.1 | 40 x 14 cMpc/h regions from 3.2 Gpc parent; m_gas 1.8e6 | Pre-JWST bolometric LF matched; JWST suggests larger SMBH contribution than predicted; predicted LF "falls off much faster" than observations at z>5 | Authors list seed mass, Eddington limiter, eps_r, 10 Myr averaging as modelling levers |
| 2505.12591 [V] | Liao 2025 | FLARES XIX | m_seed ~1.5e5 Msun | as FLARES | as FLARES | (Mergers paper) notes sensitivity to seed model | - |
| 2410.09450 [V] | Huško 2024 | SWIFT-EAGLE zoom of protocluster (SPIN_JET-type) | 1e4 Msun at z~17 in FOF halos >1e10 | Bondi; base: Eddington-capped; +SE: uncapped (peaks 10-20 Edd, tail >30); slim-disc eps_r | m_gas 1.84e6, 8 cMpc zoom from 400 cMpc parent | Base: Eddington-limited growth z=9->5.5; SE: burst at z~7.5 adds orders of magnitude (3e8 by z~7.5); both consistent with JWST intrinsic M_BH-M* (SE straddles Pacucci&Loeb relation); jets lower BH mass | Super-Eddington allowed; rare protocluster environment |
| 2509.05179 [V] | Huško 2025 | COLIBRE hybrid AGN (thick/thin/slim disc, spin, jets) in SWIFT | COLIBRE | slim disc at super-Edd | COLIBRE | Calibration/first results paper, not a JWST comparison | - |
| 2508.21126 [V] | Schaye 2025 | COLIBRE | see 2601.15207 | thermal + hybrid jet variants | 1e5/1e6/1e7 Msun particles; up to 100/200/400 cMpc | Calibrated only at z~0 | - |
| 2601.15207 [V] | Chaikin 2026 | COLIBRE m7 | 10^5.5 Msun in FoF > 5e10 Msun (m7) | Bondi w/ Krumholz turbulence+vorticity; cap 100 x Edd; eps_r 0.1 | 100 cMpc, m_gas ~1.5e7 | Only fiducial (100 Edd cap) matches JWST massive quiescent galaxy abundance z>~6; ~50% (50-70% at z>~7) of high-z BH growth is super-Eddington though only few % of time | f_Edd,max=1 or 0.1 fail; f_Edd,max=0.1 leaves BHs near seed mass |
| 2608.19007 [V] | Chaikin 2026 | COLIBRE | - | - | - | Counterparts to z>~10 JWST galaxies; "good agreement" incl. central BH masses (except UV mags, dust) | Standard physics claimed sufficient |
| 2605.31052 [V] | Chandro-Gomez 2026 | COLIBRE L200m6 (thermal) vs L200m7h (hybrid) | - | - | 200 cMpc | Hybrid (jet) model: BHs grow more slowly at early times, quenches less at z>3 | - |
| 2510.24283 [V] | Ding 2025 | FLAMINGO | - | - | 2.8 Gpc | Underpredicts bright quasars at z~1-3; 0.75 dex luminosity scatter fixes bright end, driven by low-mass BHs above Eddington; underpredicts z~4 clustering | No JWST z>5 BH comparison found |
| 2305.11932 [V] | Bennett 2023 | FABLE zoom protocluster | fiducial + earlier seeding | fiducial Edd-capped; modified mildly super-Edd | zoom | Fiducial FABLE "incapable" of reproducing brightest quasars | Earlier seeding + mildly super-Eddington |
| 2607.26177 [V] | Koudmani 2026 | AESOPICA (12 FABLE runs) + BALMERSOPICA mock selection | 1e2-1e5 Msun | varied efficiency incl. super-Edd bursts; varied SN feedback | 60 cMpc | Bulk of JWST AGN reproducible from any seed if accretion efficient; light seeds need most favourable conditions; broad-line selection recovers apparent overmassiveness; selected AGN on local M_BH-sigma | Efficient accretion (super-Edd bursts), selection modelling |
| 2603.00241 [V] | Ortame 2026 | FABLE dwarf zoom | - | sink-based accretion vs Bondi; weaker SN feedback | zoom | "Simulations struggle to reproduce this high-redshift regime"; sink-based runs accrete more, give overmassive BHs | Sink accretion, relaxed SN feedback |
| 2507.11605 [V] | Bulichi 2025 | IllustrisTNG + on-the-fly RT, protocluster from MillenniumTNG | TNG | TNG; eps_r 0.2 -> 0.1 | zoom | BHs below local M_BH-M*; AGN "significantly fainter than observed" high-z quasars | Reduced eps_r; artificial "quasar boosted" luminosity |
| 2406.02664 [V] | Weller 2025 | TNG, ASTRID | - | - | - | Quenched massive galaxies at z>3 discrepant with JWST (title) | - |
| 2506.13852 [V] | McClymont 2025 | THESAN-ZOOM (no live BHs) | - | - | high-res zooms | Assuming fundamental M_BH-M_dyn, reproduces JWST M_BH distribution incl. overmassive BHs; M_BH/M* ~0.1 at M*=1e6 to ~0.01 at 10^10.5 | Overmassiveness from gas-rich, DM-dominated hosts |
| 2408.12854 [V] | Volonteri 2024 | Obelisk (Horizon-AGN-family RAMSES zoom) | - | - | - | cLRD SEDs explained if AGN luminous and moderately attenuated; cLRDs have high Edd ratios (possibly super-Edd) and/or high M_BH/M* | - |
| 2402.18773 [V] | Jeon 2024 | GIZMO DCBH growth | 1e5-1e6 Msun DCBH | gas-swallow at Eddington vs Bondi | cosmological zoom | Overmassive massive AGN at z~7-9 need massive seeds accreting more efficiently than Bondi-Hoyle | Heavy seeds + enhanced accretion |
| 2503.14703 [V] | Jeon 2025 | A-SLOTH semi-analytic | light and heavy | incl. super-Edd fraction | - | Both pathways reproduce z~5-6 BHMF; diverge at z~10 | - |
| 2310.00202 [V] | Scoggins 2024 | Monte-Carlo merger trees (Renaissance-motivated) | massive seeds in atomic-cooling halos (OMBG, M_BH/M*>=1) | - | 10^12 halo at z=6 | Up to 60% OMBGs remain strong outliers for several 100 Myr; ~0.1-1 per NIRCam field per unit z at z>~6 | - |
| 2305.12504 [V] | Schneider 2023 | CAT semi-analytic | light + heavy | Eddington-limited (EL) vs super-Edd (SE) | - | SE better for luminosities, EL better for host M*; GN-z11 as SE (lambda 2-3) 1.5e6 Msun BH | - |
| 2305.04944 [V] | Trinca 2023 | CAT | - | - | - | AGN contribute <~10% UV at z>~10 | - |
| 2412.14248 [V] | Trinca 2024 | CAT | light + heavy | short repeated super-Edd episodes (0.5-3 Myr, duty cycle 1-4%) triggered by major mergers | - | Explains large M_BH/M*; per search-snippet, still underpredicts LRD-selected AGN ~1 dex at L_bol 1e45-1e47 (snippet, not re-verified in abstract) | Episodic super-Eddington |
| 2401.11242 [V] | Dayal 2024 | DELPHI | - | - | - | Model baselined to JWST AGN; AGN give ~23% of reionization photons | - |
| 2511.20414 [V] | Caceres-Burgos 2025 | DELPHI recalibrated | heavy 1e3-1e5 | - | - | BHs must accrete 10-100x more gas than pre-JWST calibration; still underpredicts bright end at z=7 by 1-3.2 dex, overpredicts at z=5 by 0.22-1.6 dex | Heavy seeds + strongly enhanced accretion |
| 2604.20966 [V] | Dayal 2026 | DELPHI + PHANES (PBH) | light ~100, heavy 1e3-1e5, PBH | EL and super-Edd | - | Only light seeds + Eddington-limited ruled out; M_BH/M* 0.3-1 reproduced by PBH or heavy+super-Edd | - |
| 2509.12306 [V] | Izquierdo-Villalba 2025 | L-Galaxies-BH | multiple (Pop III dominant) | - | Millennium-based | Overmassive JWST BH population "still present" even with off-centre seeding | - |
| 2511.03787 [V] | Cantarella 2025 | GAEA | - | - | Planck-Millennium | AGN important at UV LF bright end to z~8 | (galaxy-focused) |
| 2403.00074 [V] | Li 2024 | Statistical/semi-empirical | - | - | - | Selection biases + measurement errors "largely account for" the overmassive offset | No new physics needed if bias-corrected |
| 2212.04710 [V] | Volonteri 2023 | Analytic | 1e5 seed | - | - | Only overmassive, high-Edd MBHs detectable in z>9 galaxies | - |
| 2312.08422 [V] | Lupi 2024a | zoom of z~7 quasar host | - | consistent multi-regime incl. super-Edd w/ radiative+kinetic feedback | zoom | super-Edd sustained tens of Myr; growth up to 3 orders of magnitude | - |
| 2406.17847 [V] | Lupi 2024b | Spectral modelling | - | - | - | JWST M_BH uncertain up to 1 dex near/above Eddington, preferring lower masses | - |
| 2601.04955 [V] | Chon 2026 | Cosmological RHD protocluster | ~1e6 heavy seeds form naturally | sustained super-Edd | - | Grows to ~3e7 by z~8; optically thick disks give LRD-like broad Halpha (published in Nature) | - |

- Table entries are each sourced from the arXiv abstract pages: [2201.09892](https://arxiv.org/abs/2201.09892), [2402.03626](https://arxiv.org/abs/2402.03626), [2406.14658](https://arxiv.org/abs/2406.14658), [2510.01322](https://arxiv.org/abs/2510.01322), [2606.12851](https://arxiv.org/abs/2606.12851), [2604.01123](https://arxiv.org/abs/2604.01123), [2505.20439](https://arxiv.org/abs/2505.20439), [2512.13957](https://arxiv.org/abs/2512.13957), [2609.26999](https://arxiv.org/abs/2609.26999), [2305.02335](https://arxiv.org/abs/2305.02335), [2404.02815](https://arxiv.org/abs/2404.02815) (details from [HTML](https://arxiv.org/html/2404.02815)), [2505.12591](https://arxiv.org/abs/2505.12591), [2410.09450](https://arxiv.org/abs/2410.09450) (details from [HTML](https://arxiv.org/html/2410.09450)), [2509.05179](https://arxiv.org/abs/2509.05179), [2508.21126](https://arxiv.org/abs/2508.21126), [2601.15207](https://arxiv.org/abs/2601.15207) (details from [HTML](https://arxiv.org/html/2601.15207)), [2608.19007](https://arxiv.org/abs/2608.19007), [2605.31052](https://arxiv.org/abs/2605.31052), [2510.24283](https://arxiv.org/abs/2510.24283), [2305.11932](https://arxiv.org/abs/2305.11932), [2607.26177](https://arxiv.org/abs/2607.26177), [2603.00241](https://arxiv.org/abs/2603.00241), [2507.11605](https://arxiv.org/abs/2507.11605), [2406.02664](https://arxiv.org/abs/2406.02664), [2506.13852](https://arxiv.org/abs/2506.13852), [2408.12854](https://arxiv.org/abs/2408.12854), [2402.18773](https://arxiv.org/abs/2402.18773), [2503.14703](https://arxiv.org/abs/2503.14703), [2310.00202](https://arxiv.org/abs/2310.00202), [2305.12504](https://arxiv.org/abs/2305.12504), [2305.04944](https://arxiv.org/abs/2305.04944), [2412.14248](https://arxiv.org/abs/2412.14248), [2401.11242](https://arxiv.org/abs/2401.11242), [2511.20414](https://arxiv.org/abs/2511.20414), [2604.20966](https://arxiv.org/abs/2604.20966), [2509.12306](https://arxiv.org/abs/2509.12306), [2511.03787](https://arxiv.org/abs/2511.03787), [2403.00074](https://arxiv.org/abs/2403.00074), [2212.04710](https://arxiv.org/abs/2212.04710), [2312.08422](https://arxiv.org/abs/2312.08422), [2406.17847](https://arxiv.org/abs/2406.17847), [2601.04955](https://arxiv.org/abs/2601.04955)
- Chon+2026 appears in Nature as "Overmassive black holes and little red dots naturally form in simulations" — [Nature](https://www.nature.com/articles/s41586-026-10985-8)
- CAT "underpredicts LRD AGN by ~1 dex at L_bol 1e45-1e47" comes from a search-engine summary of the 2412.14248 PDF, not from the abstract — [arXiv PDF](https://arxiv.org/pdf/2412.14248) (treat as unverified detail)

### Inferences
- The "underprediction" is quoted in different currencies: ~1 dex in M_BH/M* (BRAHMA strict vs P23), >~2 dex in LRD number density (ASTRID), 1-3.2 dex at the bright AGN LF end at z=7 (DELPHI), qualitative "falls off much faster" (FLARES). Compare like with like when synthesising.

### Gaps
- Exact numeric seed/box parameters for ASTRID (the abstracts fetched do not quote them); ASTRID is commonly described as 250 cMpc/h with ~3e4-3e5 Msun/h seeds, but not verified in this session.

## Q1. Which simulations/models claim tension with JWST?

### Takeaway
Tension is claimed by FLARES/EAGLE (AGN LF falls off too fast at z>5), ASTRID (LRDs >~2 dex too rare; BHs less massive at fixed M* than JWST), BRAHMA with strict DCBH seeding (~10x below P23 M_BH-M*), TNG/MillenniumTNG RT zooms (BHs under local relation, AGN too faint), fiducial FABLE, DELPHI (bright end at z=7 short by 1-3.2 dex even after recalibration), and SEEDZ (feedback caps z>12.5 BHs at ~1e6 Msun).

### Cited Findings
- Six cosmological sims (Illustris, TNG100, TNG300, Horizon-AGN, EAGLE, SIMBA) do not agree whether z>4 BHs are over- or under-massive at fixed M* — [Habouzit+2022](https://arxiv.org/abs/2201.09892)
- FLARES: pre-JWST bolometric LF matched; "recent JWST observations appear to suggest a larger contribution of SMBHs than previously observed, or predicted by FLARES" — [Wilkins+2024](https://arxiv.org/abs/2404.02815); at z>5 the predicted LF "falls off much faster than the observations"; He+23 z~4 constraints imply ~0.5 dex more BHs than FLARES z=5 prediction — [FLARES XV HTML](https://arxiv.org/html/2404.02815)
- ASTRID: applying a gas-enshrouded AGN model, LRD abundance remains >~2 dex below observations because ASTRID lacks overmassive BHs — [LaChance+2025](https://arxiv.org/abs/2512.13957)
- ASTRID cannot reproduce the high-mass JWST BHs (GN-z11/CEERS-1019) without early merger-driven assembly — [Zhou+2026 AMBRA](https://arxiv.org/abs/2604.01123)
- BRAHMA strict DCBH seeding: M_BH-M* falls ~10x below Pacucci+23 at z~4 — [Bhowmick+2024](https://arxiv.org/abs/2406.14658)
- BRAHMA with IllustrisTNG feedback: accretion strongly suppressed at z>~9; can't reach >~1e7 by z~9-10 as inferred for GHZ9/UHZ1/CAPERS-LRD-z9 — [Bhowmick+2025](https://arxiv.org/abs/2510.01322)
- BRAHMA overmassive realization still needs ~100% gas-enshrouded duty cycle for LRD abundance and lacks M_BH<~1e7 LRDs — [LaChance+2025](https://arxiv.org/abs/2512.13957)
- TNG + RT protocluster from MillenniumTNG: BHs lie below the local relation; even with eps_r 0.2->0.1 AGN remain significantly fainter than observed quasars — [Bulichi+2025](https://arxiv.org/abs/2507.11605)
- Fiducial FABLE "incapable of reproducing the brightest quasars" — [Bennett+2023](https://arxiv.org/abs/2305.11932); FABLE-based dwarf zoom: "Simulations struggle to reproduce this high-redshift regime" — [Ortame+2026](https://arxiv.org/abs/2603.00241)
- DELPHI recalibrated to JWST: BHs must accrete 10-100x more gas than pre-JWST calibration, yet bright end at z=7 underpredicted by 1-3.2 dex, z=5 overpredicted by 0.22-1.6 dex — [Caceres-Burgos+2025](https://arxiv.org/abs/2511.20414)
- DELPHI/PHANES: light seeds + Eddington-limited accretion is the only model ruled out — [Dayal 2026](https://arxiv.org/abs/2604.20966)
- SEEDZ: BH feedback evacuates host; unless feedback is very ineffective or "contained close to the MBH", max BH mass before z=12.5 should not significantly exceed 1e6 Msun — [Prole+2026](https://arxiv.org/abs/2602.09104)
- Super-Eddington in small (1e9 Msun) merging halos is suppressed by feedback (kinetic dominant); SE episodes post-merger only if feedback off — [Caleno+2026](https://arxiv.org/abs/2606.04081)
- CAT: Eddington-limited model matches host M* but not luminosities; SE model matches luminosities — [Schneider+2023](https://arxiv.org/abs/2305.12504)
- FLAMINGO underpredicts bright quasars at z~1-3 and z~4 clustering (no z>5 JWST comparison) — [Ding+2025](https://arxiv.org/abs/2510.24283)

### Inferences
- The common failure mode: Eddington-capped Bondi accretion + strong early SN/AGN thermal feedback in low-mass halos. Tension is strongest in abundance of faint/moderate AGN (LRD-like, M_BH~1e6-1e8) rather than in the most extreme quasars, which zooms of rare overdensities can produce.

### Gaps
- Habouzit 2024/2025 follow-up specifically on JWST tension, Weller+2023 BRAHMA, Kannan/THESAN live-BH paper, Koudmani+2024, Pacucci & Loeb 2024 "mildly super-Eddington LRDs", NewHorizon super-Eddington JWST comparison, Romulus, SIMBA, Magneticum, Dark Sage, MillenniumTNG main-box JWST BH paper: not located in arXiv searches this session — do not cite without checking.

## Q2. Which claim they CAN reproduce JWST BHs, and under which assumptions?

### Takeaway
Reproduction claims come with explicit enabling assumptions: (a) super-Eddington accretion (SWIFT-EAGLE protocluster, COLIBRE 100-Edd cap, CAT episodic SE, AESOPICA, Lupi zooms, Chon RHD); (b) lenient/abundant heavy seeds with fast mergers (BRAHMA lenient, AMBRA); (c) selection effects / mass systematics (Li+2024, AESOPICA, Lupi 2024b, Trinca 2026, THESAN-ZOOM M_dyn argument). No large-volume standard model reproduces the LRD abundance without an extra enshrouded-phase assumption.

### Cited Findings
- SWIFT-EAGLE zoom: BH masses consistent with JWST intrinsic M_BH-M*; "galaxy formation models using LCDM are capable of reproducing the observed massive BHs" — [Huško+2024](https://arxiv.org/abs/2410.09450). Base (Eddington-capped) model already near Pacucci & Loeb relation by z~4 in this rare protocluster; SE run straddles it — [HTML](https://arxiv.org/html/2410.09450)
- COLIBRE fiducial (cap 100 Edd) uniquely matches z>~6 quiescent-galaxy counts; ~50% of BH growth super-Eddington — [Chaikin+2026](https://arxiv.org/abs/2601.15207); COLIBRE counterparts of z>~10 galaxies agree incl. central BH masses — [Chaikin+2026b](https://arxiv.org/abs/2608.19007)
- BRAHMA lenient: 10-100x above local relation, consistent with several JWST AGN — [Bhowmick+2024a](https://arxiv.org/abs/2402.03626); reproduces P23 only with lenient seeding and <=750 Myr merger delays — [Bhowmick+2024b](https://arxiv.org/abs/2406.14658)
- AMBRA: abundant early seeds + mergers explain several JWST massive BHs without sustained SE — [Zhou+2026](https://arxiv.org/abs/2604.01123)
- AESOPICA: any seed works if accretion efficient; broad-line selection recovers apparent overmassiveness — [Koudmani+2026](https://arxiv.org/abs/2607.26177)
- CAT: short repeated SE bursts (0.5-3 Myr, duty cycle 1-4%) after major mergers explain M_BH/M* and help the JWST AGN LF — [Trinca+2024](https://arxiv.org/abs/2412.14248)
- Lupi zoom: SE phases sustained tens of Myr, growth up to 3 orders of magnitude; moderate spin lowers feedback efficiency — [Lupi+2024a](https://arxiv.org/abs/2312.08422)
- THESAN-ZOOM (no live BHs): a fundamental M_BH-M_dyn relation reproduces the JWST M_BH distribution — [McClymont+2025](https://arxiv.org/abs/2506.13852)
- Selection biases + measurement uncertainty largely account for the offset — [Li+2024](https://arxiv.org/abs/2403.00074); stacking finds median BHs 10^5.2-10^6.1 in 10^7.8-10^8.6 hosts, at most 10x overmassive, consistent with light seeds — [Brooks+2025](https://arxiv.org/abs/2511.19609)
- JWST masses could be overestimated by up to 1 dex near/above Eddington — [Lupi+2024b](https://arxiv.org/abs/2406.17847); X-ray weakness + broad lines favour 1e6-1e7 BHs at f_Edd>>1, consistent with or below local relation — [Trinca+2026](https://arxiv.org/abs/2602.22305)
- Obelisk: cLRD colours reproduced for luminous, moderately attenuated AGN with high Edd ratio and/or high M_BH/M* — [Volonteri+2024](https://arxiv.org/abs/2408.12854)
- L-Galaxies-BH retains the overmassive JWST population even with off-centre seeding — [Izquierdo-Villalba+2025](https://arxiv.org/abs/2509.12306)

### Inferences
- "ASTRID finds overmassive BHs naturally" is not supported by what was found: LaChance+2025 explicitly says ASTRID lacks overmassive BHs. The ASTRID-family success comes only with BRAHMA seeding (AMBRA).

### Gaps
- No verified Horizon-AGN or NewHorizon paper claiming JWST reproduction found (only Obelisk, which is a Horizon-AGN-family zoom).

## Q3. EAGLE-like models (EAGLE, FLARES, SWIFT-EAGLE, COLIBRE, FLAMINGO): z>5 predictions and resolution/seeding limits

### Takeaway
EAGLE-family models seed ~1e4-3e5 Msun BHs only in haloes >=1e10-5e10 Msun and grow them via Bondi(-Krumholz) capped at Eddington (EAGLE/FLARES) or 100 Edd (COLIBRE). In representative volumes at m_gas~1e6-1e7 they produce few z~6 BHs above ~1e7 except in rare overdensities (FLARES >1e9 at z=5 only via 3.2 Gpc parent selection; SWIFT-EAGLE protocluster zoom 1e9 by z~5). A 36 cMpc box with m_gas~8.8e6 and a 1e5 seed reaching only ~1e6 Msun at z=6 is consistent with this: small volume misses rare peaks, and at ~1e7 particle mass Bondi rates in low-mass haloes are low, and COLIBRE shows Eddington-capped m7 runs leave BHs much smaller (0.5-0.7 dex lower at z=7.5) or near seed mass (cap 0.1).

### Cited Findings
- FLARES (EAGLE AGNdT9): seed 1e5/h in halos >1e10/h; Eddington cap; eps_r=0.1; C_visc=2pi x1e2; m_gas 1.8e6; BHs treated as resolved only above 1e7 Msun; >1e9 at z=5 and >1e8 up to z=9 from 40 overdensity-weighted regions — [FLARES XV HTML](https://arxiv.org/html/2404.02815)
- FLARES authors note a larger seed mass could help at high z but add tension at z~5; also list Eddington limiter and eps_r — [FLARES XV HTML](https://arxiv.org/html/2404.02815)
- FLARES XIX: seed m_seed ~1.5e5; EAGLE parameters calibrated at z~0.1 assuming that seed — [Liao+2025](https://arxiv.org/abs/2505.12591)
- SWIFT-EAGLE protocluster zoom (m_gas 1.84e6, seed 1e4 in FOF>1e10): Eddington-capped base grows at Eddington z=9->5.5 to ~2e9 by z~5.2; SE run reaches 3e8 by z~7.5; jets keep BH <1e8 to z~4; authors call long Eddington-limited plateaus "entirely artificial behaviour" — [Huško+2024 HTML](https://arxiv.org/html/2410.09450)
- Huško+2024 caveats: single rare protocluster; EAGLE calibrated at z=0 and not designed for high-z BHs; seed mass sensitivity not studied — [Huško+2024 HTML](https://arxiv.org/html/2410.09450)
- COLIBRE m7 (m_gas ~1.47e7, comparable to user's 8.8e6): seed 10^5.5 in FoF >5e10; Bondi+Krumholz turbulence/vorticity; fiducial cap 100 Edd; at z=7.5 BHs in M*>~1e10 hosts are 0.5-0.7 dex more massive with cap 100 than cap 1; cap 0.1 leaves BHs near seed mass; m6 (1.8e6) and m5 (2.3e5) also show SE importance — [Chaikin+2026 HTML](https://arxiv.org/html/2601.15207)
- COLIBRE resolutions ~1e5/1e6/1e7 Msun in up to 100/200/400 cMpc boxes; hybrid spin-jet AGN variant exists — [Schaye+2025](https://arxiv.org/abs/2508.21126); hybrid (jet) model BHs grow more slowly in early Universe than thermal — [Chandro-Gomez+2026](https://arxiv.org/abs/2605.31052)
- Hybrid SWIFT/COLIBRE AGN model with thick/thin/slim disc states and spin-dependent jets — [Huško+2025](https://arxiv.org/abs/2509.05179)
- FLAMINGO: low-mass BHs radiating above Eddington drive bright-QLF boost when scatter added (z~1-3, not z>5) — [Ding+2025](https://arxiv.org/abs/2510.24283)
- EAGLE reference model: seed 1e5/h Msun in haloes 1e10/h — [Schaye+2015, arXiv:1407.7040 [M]](https://arxiv.org/abs/1407.7040); SN feedback regulates BH growth below a critical halo mass ~1e12 Msun in EAGLE — [Bower+2017, arXiv:1607.07445 [M]](https://arxiv.org/abs/1607.07445) (both from memory, not re-fetched)

### Inferences
- For the user's run (36 cMpc, m_gas 8.8e6, 1e5 seed, max ~1e6 at z=6): (1) a 36 cMpc box has ~1/2000 of FLARES' effective parent volume, so the rare overdensities that host 1e8-1e9 BHs at z~6 in FLARES/protocluster zooms are essentially absent; (2) at m7-like resolution with seed only ~1-10% of m_gas, the BH sits below the "resolved" regime (FLARES treats BHs resolved only above 1e7); (3) Eddington caps or Bondi in SN-heated low-mass haloes stall growth — COLIBRE shows lifting the cap to 100 Edd adds ~0.5-0.7 dex by z=7.5 in massive hosts at the same resolution. A boost/SE cap test plus a larger box or zoom of an overdensity are the levers the literature uses.
- Huško+2024's SPIN_JET result (jets lower BH mass) suggests jet feedback in SPIN_JET runs will further suppress early growth relative to thermal-only.

### Gaps
- No paper found giving a full z>5 BH mass function from the EAGLE 100 Mpc reference box or COLIBRE vs JWST BHMF; no explicit resolution-convergence study of z>5 BH growth in EAGLE-like models was located.

## Q4. Super-Eddington growth with confined/suppressed feedback, and "black hole star"/envelope phases in simulations

### Takeaway
Simulations agree super-Eddington bursts can drive orders-of-magnitude growth, but only if feedback does not couple efficiently (low kinetic/thermal efficiency, moderate spin, dynamical misaligned inflows). Explicit envelope/"BH-star" phases are mostly post-processing assumptions (gas-enshrouded AGN SED models) or emergent in small-scale RHD (Chon+2026 optically thick disks), not a subgrid ingredient of large-volume runs.

### Cited Findings
- SWIFT-EAGLE: uncapped SE gives a short intense burst at z~7.5 with orders-of-magnitude growth, then feedback halts BH and galaxy growth; galaxy half as massive and ~10x more extended by z~4 — [Huško+2024](https://arxiv.org/abs/2410.09450)
- Lupi zoom: SE phases tens of Myr; growth depends on kinetic feedback strength; moderate spin lowers feedback efficiency — [Lupi+2024a](https://arxiv.org/abs/2312.08422)
- Quasar host zoom with SE: ~10% of lifetime quenched after SE growth; system can resemble LRDs or quenched galaxies at different stages — [Quadri+2025](https://arxiv.org/abs/2505.05556)
- Protogalactic core SE (slim disc): up to 1e5 Msun accreted in 1e3-1e4 yr from light seeds; stalls <~1 Myr from gas exhaustion; gives overmassive BHs — [Zana+2025](https://arxiv.org/abs/2508.21114)
- Sub-pc sims: SE sustained ~100 kyr only with very weak thermal feedback efficiency — [Gordon+2024](https://arxiv.org/abs/2412.06888)
- GIZMO super-Eddington spin subgrid: SE episodes need misaligned inflows / highly dynamical environment — [Kao+2025](https://arxiv.org/abs/2504.19281)
- SEEDZ: SE bursts 5-30 Myr give ~1e6 by z=12.5, then self-feedback evacuates halo; higher masses only if feedback "contained close to the MBH" or weak — [Prole+2026](https://arxiv.org/abs/2602.09104)
- Major mergers in 1e9 halos do not trigger sustained SE when feedback on — [Caleno+2026](https://arxiv.org/abs/2606.04081)
- Cosmological RHD: ~1e6 heavy seeds form; dense optically thick disks produce LRD-like broad Halpha; sustained SE to ~3e7 by z~8 — "short-lived, enshrouded phase" — [Chon+2026](https://arxiv.org/abs/2601.04955)
- Gas-enshrouded AGN SED model (Balmer break from unresolved dense gas) applied to BRAHMA/ASTRID/AMBRA in post-processing — [LaChance+2025](https://arxiv.org/abs/2512.13957), [LaChance+2026](https://arxiv.org/abs/2609.26999)
- Self-shadowed SE funnel with overcooled corona explains X-ray weakness — [Trinca+2026](https://arxiv.org/abs/2602.22305)

### Inferences
- For SWIFT SPIN_JET: allowing SE (slim-disc branch, jet efficiency low near Eddington) is the closest literature analogue to "confined feedback"; Huško+2024 shows jets reduce BH mass, so suppressing jet efficiency in the SE regime is the lever consistent with Lupi's moderate-spin argument.

### Gaps
- No large-volume cosmological simulation with an explicit subgrid "black hole star"/quasi-star envelope that suppresses feedback was found. No verified paper on NewHorizon with super-Eddington vs JWST.
