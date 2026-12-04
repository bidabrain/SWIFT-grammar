# JWST abundance of faint AGN / Little Red Dots at z~4–9 vs quasar LFs and models (2023–2026)

Verification note: every arXiv ID below was checked against its arXiv abstract page or the arXiv API (title + first author + date) during this session (2026-12-04), unless marked [UNVERIFIED]. Numbers marked "abstract" come from the arXiv abstract; numbers marked "text/table" come from the arXiv HTML full text, read through a fetch tool that summarized it (so treat table digits as transcribed, not re-checked line by line).

Units: per-magnitude LFs are in cMpc^-3 mag^-1. Per-dex LFs and mass functions are in cMpc^-3 dex^-1. Cumulative densities are in cMpc^-3. "Mpc" in some papers means comoving Mpc.

## Q1. Measured number densities, LFs and BH mass functions, and the excess over quasar-LF extrapolations

### Takeaway
The broad-line AGN (BLAGN) and LRD samples agree to within a factor of ~2–3. Their UV LF sits at about 10^-5 to 3x10^-5 cMpc^-3 mag^-1 over M_UV ~ -17 to -20 at z~4.5–8.5, and integrating over -17 to -21 gives roughly 10^-4 cMpc^-3. Their bolometric LF is about 10^-4–10^-5 cMpc^-3 dex^-1 at L_bol ~ 10^45–10^46.5 erg/s (if all LRDs are AGN). The BH mass function at z~5 is about 10^-3.6 cMpc^-3 dex^-1 at M_BH ~ 10^6–10^7 Msun. The usual headline is an excess of 10x ("1 dex") to 100x ("2 dex"), and up to 2–3 dex at the faint end, over extrapolated UV-selected quasar LFs. The excess is only about 4–10x relative to X-ray-selected AGN. About 1–5% of UV-selected galaxies host these objects, rising to ~10% at the bright end.

### Cited Findings

**Harikane et al. 2023: arXiv:2303.11946** (ApJ). Sample: 10 type-1 AGN out of 185 NIRSpec-confirmed galaxies (CEERS/GLASS/ERO) at z_spec = 4.015–6.936, with M_BH ~ 10^6–10^8 Msun. Broad-line fraction ~5%, higher than at z~0. They state that the "number density of such faint AGNs is higher than an extrapolation of the quasar luminosity function". The abstract gives no numeric factor. AGN contribute at most ~50% of reionization photons at z~6. — [arXiv:2303.11946](https://arxiv.org/abs/2303.11946)

**Kocevski et al. 2023 ("Hidden Little Monsters"): arXiv:2302.00012**. CEERS, 2 BLAGN at z = 5.24 and 5.62 with M_BH ~ 10^7 Msun. This is an early demonstration, not an LF paper. — [arXiv:2302.00012](https://arxiv.org/abs/2302.00012)

**Matthee et al. 2024: arXiv:2306.05448** (ApJ 963, 129). EIGER + FRESCO NIRCam grism, 20 broad Hα emitters at z = 4.2–5.5, FWHM ~ 1200–3700 km/s, M_BH ~ 10^7–10^8 Msun.
- Number density ≈10^-5 cMpc^-3 for M_UV = -21 to -18.
- This is "an order of magnitude higher than expected from extrapolating quasar UV luminosity functions".
- These AGN occur in fewer than 1% of star-forming galaxies at z~5.
- "The SMBH mass function agrees with large cosmological simulations" (abstract).
- [arXiv:2306.05448](https://arxiv.org/abs/2306.05448); [ADS 2024ApJ...963..129M](https://ui.adsabs.harvard.edu/abs/2024ApJ...963..129M)

**Labbé et al. 2023/2025 (UNCOVER): arXiv:2306.07320**. Abell 2744, ~45 arcmin^2, 26 LRDs at 3 < z_phot < 7 with F444W < 27.7. They have M_1450 ≈ -14 to -18 but inferred L_bol = 10^43–10^46 erg/s. Reddened AGN are "at least ten times more numerous than UV-luminous AGN at the same intrinsic bolometric luminosity". — [arXiv:2306.07320](https://arxiv.org/abs/2306.07320)

**Labbé et al. 2024: arXiv:2412.04557**. Single ultraluminous LRD (A744-45924, z = 4.47, M_BH ~ 10^9 Msun, more than 10x X-ray underluminous). This is a source study, not a demographics paper. — [arXiv:2412.04557](https://arxiv.org/abs/2412.04557)

**Greene et al. 2024 (UNCOVER spectroscopy): arXiv:2309.05714**. 15 NIRSpec/PRISM spectra of compact red candidates.
- 60% show broad Hα; at least 80% are AGN for F277W-F444W > 1.6.
- M_BH = 10^7–10^9 Msun at ~10–40% of Eddington.
- Number densities "~10^-5 Mpc^-3 mag^-1, 100 times more common than the faintest UV-selected quasars", while accounting for ~1% of UV-selected galaxies.
- [arXiv:2309.05714](https://arxiv.org/abs/2309.05714)

**Maiolino et al. 2024 (JADES): arXiv:2308.01230**. 12 new BLAGN at 4 < z < 7 plus GN-z11. M_BH = 4x10^5 to 8x10^7 Msun and L_AGN ~ 10^44–10^45 erg/s. Small BHs (~10^6 Msun) accrete at or above Eddington. The broad-line AGN fraction with L_AGN > 10^44 erg/s among galaxies at 4 < z < 6 is about 10%. — [arXiv:2308.01230](https://arxiv.org/abs/2308.01230)

**Kokorev et al. 2024: arXiv:2401.09981** (ApJ). Photometric census of 260 LRDs at 4 < z_phot < 9 over ~640 arcmin^2 of blank fields, with L_bol = 10^44–10^47 erg/s and M_UV ≈ -17 to -22.
- UV LF (log Φ, cMpc^-3 mag^-1, text Table 2):
  - z = 4.5–6.5: -4.56 (M_UV = -17), -4.49 (-18), -4.79 (-19), -5.19 (-20), -6.21 (-21).
  - z = 6.5–8.5: -4.58, -4.95, -5.02, -5.58, -6.12.
- About 100x higher than UV-selected quasars at similar magnitudes (abstract). The text gives 2–3 dex at z~7 for M_UV > -22, compared with Matsuoka et al.
- Fraction of UV-selected galaxies: ~3–5% in Sec. IV.2, ~1–2% in the Discussion, and ~10% at M_UV ~ -22, z~7 in the abstract. These are internally inconsistent.
- Lower-limit BHMF at z~5 (λ_Edd = 1): log Φ ≈ -4.19 (10^6 Msun), -4.60 (10^7), -5.91 (10^8) cMpc^-3 dex^-1. Compared with EAGLE and DELPHI and found "consistent with both theory and previous JWST observations".
- [arXiv:2401.09981](https://arxiv.org/abs/2401.09981) (values from the [HTML text](https://arxiv.org/html/2401.09981v4))

**Kocevski et al. 2024/2025 (LRD census; ApJ 2025): arXiv:2404.03576**. 341 LRDs at z~2–11 from CEERS, PRIMER, JADES, UNCOVER and NGDEEP (~588 arcmin^2).
- UV LF (log Φ, cMpc^-3 mag^-1, text Table 4):
  - z = 4.5–6.5: -4.59 (M_UV = -17), -4.53 (-18), -4.69 (-19), -5.10 (-20), -5.96 (-21).
  - z = 6.5–8.5: -4.53, -4.61, -4.87, -5.23, -5.87, and -6.35 at M_UV = -22.
- Excess: "~1 dex more numerous than X-ray and UV selected AGN at z~5–7" (abstract). The text gives ~4x over X-ray AGN at M_UV = -19 (z~5), ~10x over UV-selected AGN at z~7, and 2–3 dex over ground-based QLF extrapolations.
- Fraction: ~3% of galaxies at M_UV = -20 at z~7, ~10% at M_UV = -22 (based on 1 object).
- Confirmed AGN fraction is 71% for F444W < 26.5 (RUBIES spectra).
- [arXiv:2404.03576](https://arxiv.org/abs/2404.03576); [HTML](https://arxiv.org/html/2404.03576v3)

**Akins et al. 2024 (COSMOS-Web): arXiv:2406.10341**. 434 LRDs over 0.54 deg^2 at z~5–9.
- Bolometric LF if AGN-dominated (log φ, cMpc^-3 dex^-1, text Table 2):
  - z = 5–7: -3.99 (L_bol = 10^45), -4.39 (10^45.5), -4.54 (10^46), -4.80 (10^46.5), -5.32 (10^47).
  - z = 7–9: -4.19 (10^45.5) to -5.32 (10^47).
- About 100x the UV-selected quasar bolometric LF (Shen et al. 2020 at z~6), i.e. ~2 dex over L_bol ~ 10^45–10^47.
- Implied BHAD ~10^-4 Msun/yr/cMpc^3 is non-evolving from z~2–9. This is about an order of magnitude above the scaled SFRD and "several orders of magnitude above X-ray extrapolations".
- Under the star-forming interpretation, M* ~ 10^8.5–10^10 Msun; without MIRI the implied mass function is inconsistent with ΛCDM.
- [arXiv:2406.10341](https://arxiv.org/abs/2406.10341); [HTML](https://arxiv.org/html/2406.10341v1)

**Taylor et al. 2024/2025 (CEERS + RUBIES BHMF at 3.5 < z < 6): arXiv:2409.06772**. 50 BLAGN in v1 abstract (62 in later text), of which 10–21 are LRDs.
- Completeness-corrected BHMF (log Φ, cMpc^-3 dex^-1, from text Table 3): ≈ -3.59 (log M_BH = 6.25), -3.56 (6.75), -3.95 (7.25), -4.44 (7.75), -5.12 (8.25).
- "Consistent with a variety of theoretical models": SC-SAM (Yung et al.), CAT (Trinca et al., Eddington-limited), FLARES, Li et al., Jeon et al., and Trinity. Trinity's BLAGN-only curve is offset by 1–2 dex.
- The BHMF is a featureless power law, with no visible seeding signature by z~5–6.
- BLAGN hosts make up less than 10% of the total UV luminosity density except at the bright end.
- [arXiv:2409.06772](https://arxiv.org/abs/2409.06772); [HTML](https://arxiv.org/html/2409.06772v2)

**Taylor et al. 2026 (broad Hβ at 7 < z < 9.5): arXiv:2610.37564**. 20 broad-Hβ sources from 21,770 PRISM spectra (1942 arcmin^2), all LRD-like, with M_BH = 4.2x10^6–2.1x10^8 Msun.
- The BHMF normalization rises by ≈1.0 dex from z~8 to 5, consistent with average growth at f_Edd ≈ 0.1.
- BHAD = 4.8 (+5.8/-2.6) x10^-7 Msun/yr/cMpc^3, in disagreement with earlier X-ray-based models.
- [arXiv:2610.37564](https://arxiv.org/abs/2610.37564)

**Lin, Xiaojing et al. 2024 (ASPIRE): arXiv:2407.17570** (ApJ 974, 147). 16 broad Hα emitters at z≈4–5 over 275 arcmin^2 (NIRCam WFSS), M_BH = 10^7–10^8 Msun, L_bol = 10^44.5–10^45.5 erg/s, λ_Edd = 0.07–0.47. The AGN fraction increases toward higher L_Hα. The "10–100x above QLF" figure appears in its introduction as a citation, not as its own measurement. — [arXiv:2407.17570](https://arxiv.org/abs/2407.17570). Note: Lin, Ruqiu et al. 2024 (arXiv:2412.08396) is a different paper on local green-pea analogs, not a demographics study ([arXiv:2412.08396](https://arxiv.org/abs/2412.08396)).

**Lin, Xiaojing et al. 2025 (COSMOS-3D first 10%): arXiv:2504.08039**. 13 BLAGN at z = 5–8 from grism data, 10 of them with β_opt > 0. They give the Hα LF at z≈5–6, which shows possible evolution relative to z≈4–5, and the Hβ LF at z~8. Number density is "two orders of magnitude higher than ... the quasar LF based on rest-frame UV-selected samples". — [arXiv:2504.08039](https://arxiv.org/abs/2504.08039)

**Zhang, Junyu et al. 2025 (GOODS-N: CONGRESS + FRESCO + JADES): arXiv:2505.02895**. 19 broad Hα emitters at z≈4–5.5, typically at ~10% Eddington, with a broad-Hα LF consistent with the literature.
- 42% of broad-line AGN fail LRD colour cuts.
- 68% of colour-selected LRDs with grism Hα show no broad line.
- So LRD and BLAGN samples overlap only partially.
- [arXiv:2505.02895](https://arxiv.org/abs/2505.02895)

**Zhuang et al. 2025 (NEXUS): arXiv:2505.20393**. 23 BLAGN at 3 ≲ z ≲ 6 over 100 arcmin^2 of grism data, 15 of them LRDs. LRD number density is ~10^-5 cMpc^-3, with a hint of decline toward lower z. Median λ_Edd ≈ 0.4. — [arXiv:2505.20393](https://arxiv.org/abs/2505.20393)

**Hviding et al. 2025 (RUBIES census; A&A 702, A57): arXiv:2506.05459**. Of ~1500 galaxies at z > 3.1, 80 are broad-line sources, 36 of them spectroscopic LRDs. "All V-shaped point sources have broad lines." Photometric selections recover only 50–62% of the spectroscopic LRDs down to F444W < 26.5, so photometric number densities are likely incomplete. — [arXiv:2506.05459](https://arxiv.org/abs/2506.05459)

**Juodžbalis et al. 2025 (JADES BLAGN census): arXiv:2504.03551**. 34 type-1 AGN at 1.5 < z < 9 with M_BH = 10^6–10^9 Msun, down to L_bol ~ 10^43 erg/s, mostly sub-Eddington (< 0.5 L_Edd). The UV LF shows large cosmic variance. They argue against BH masses being overestimated by orders of magnitude. — [arXiv:2504.03551](https://arxiv.org/abs/2504.03551)

**Geris et al. 2025 (JADES stacks): arXiv:2506.22147**. Stacks of ~600 NIRSpec spectra at 3 < z < 7 reveal broad Hα from a hidden population of M_BH ~ few x10^6 Msun at L/L_Edd ~ 0.02–0.1. The BHMF at 3 < z < 5 rises steeply at low mass, consistent with models of short super-Eddington bursts. — [arXiv:2506.22147](https://arxiv.org/abs/2506.22147)

**Guo et al. 2024 (CEERS dual-line emitters, z = 5.03–5.26): arXiv:2409.19205**. 58 compact Hβ+[OIII] and Hα emitters, if AGN-dominated, have L_bol = 2x10^43–3x10^44 erg/s. Their number density is 2 dex above the UV-quasar extrapolation, which requires an AGN duty cycle of ~10%. — [arXiv:2409.19205](https://arxiv.org/abs/2409.19205)

**Ma et al. 2025a ("No luminous LRDs"): arXiv:2509.02662**. Over more than 15 deg^2 at 4.5 < z < 4.9 they find a single bright LRD (K < 23.7), giving n(M_5100 < -23.5) ≈ 10^-8 cMpc^-3. That is about 10x less abundant than UV quasars at the same optical luminosity. The LRD optical LF cuts off sharply at λL_5100 ≈ 2.5x10^44 erg/s, ≥20x below the QLF knee. They restate the general LRD density as ~10^-4–10^-5 cMpc^-3, 100x the extrapolated QLF. — [arXiv:2509.02662](https://arxiv.org/abs/2509.02662)

**Habouzit et al. 2025 (compilation): arXiv:2405.05319**. JWST AGN candidates have about 10^-5 cMpc^-3 mag^-1 at z~4–6. "Broad-line AGN are about a hundred times more numerous than the faint end of the UV-bright quasar population at z~5–6." JWST BHMF constraints are ~0.5–1 dex above HSC/SDSS BLAGN at z~4. — [arXiv:2405.05319](https://arxiv.org/abs/2405.05319); [HTML](https://arxiv.org/html/2405.05319v2)

**Pizzati et al. 2025: arXiv:2409.18208**. Taking LRDs at ≈10^-5 cMpc^-3, the implied obscured:unobscured ratio rises from ≈20:1 at z≈4 to ≈2300:1 at z≈7. — [arXiv:2409.18208](https://arxiv.org/abs/2409.18208)

**Euclid Q1 (Bisigello et al.) 2025: arXiv:2503.15323**. 3341 LRD candidates at z = 0.33–3.6 over 63 deg^2. Their UV LF rises toward z = 1.5–2.5, which conflicts with JWST, but the IRAC-detected robust subsample shows less evolution. LRDs are not the dominant AGN population at z < 4 for M_UV < -21. — [arXiv:2503.15323](https://arxiv.org/abs/2503.15323)

### Inferences
- Integrating the Kocevski+2024 UV LF at z = 4.5–6.5 over M_UV = -17 to -21 (1-mag bins) gives ≈8.5x10^-5 cMpc^-3. Kokorev+2024 gives ≈7x10^-5 cMpc^-3. Akins+2024, integrated over L_bol = 10^45–10^47 at z = 5–7 (0.5-dex bins), gives ≈1x10^-4 cMpc^-3. Integrating Taylor+2024 over M_BH = 10^6–10^8.5 Msun at 3.5 < z < 6 gives ≈3.4x10^-4 cMpc^-3 (all BLAGN, not only LRDs). These are my own integrations of the tabulated values.
- In the user's 36 cMpc box (V ≈ 4.7x10^4 cMpc^3), 10^-4 cMpc^-3 is about 5 objects and 2x10^-4 cMpc^-3 is about 9 objects. The boosted run has ~2x10^-4 cMpc^-3 super-Eddington BHs at z~6. That is comparable to, or slightly above, the observed total LRD/BLAGN abundance (~0.7–3x10^-4 cMpc^-3), and close to the BRAHMA gas-enshrouded LRD density of ~2x10^-4 Mpc^-3 (LaChance+2025, see Q2). Two caveats: observed LRDs mostly have M_BH ~ 10^6.5–10^8 Msun and λ_Edd ~ 0.1–1, not necessarily λ_Edd > 1, and Poisson and cosmic variance in a box this size will be large.
- The excess factor depends on the comparison population. It is ~100x (2 dex) against extrapolated UV-quasar LFs at fixed M_UV or L_bol, and only ~4–10x against X-ray AGN LFs. It also shrinks if L_bol is overestimated (see Q4).

### Gaps
- Harikane+2023 and Matthee+2024 per-bin LF values were not extracted from the full text; only the abstract-level ≈10^-5 cMpc^-3 is cited.
- A separate "Kocevski+2025" demographics paper (other than the ApJ 2025 publication of arXiv:2404.03576) was not found. Treat "Kocevski+2025" as the published version of 2404.03576 unless the user meant another paper.
- Greene et al. 2025 and Akins et al. 2025 follow-ups were not located or verified in this session.

## Q2. Direct comparisons with simulations and SAMs, and the quoted factor of discrepancy

### Takeaway
Most models agree on the BH mass function (Taylor+2024: SC-SAM, CAT, FLARES; Kokorev: EAGLE, DELPHI; Matthee: "large cosmological simulations"; Porras-Valverde: SAMs). Raw AGN bolometric LFs from the big hydro sims (Habouzit+2025) bracket the JWST data, with spreads of more than 1 dex at L_bol ~ 10^44. The real tension appears once LRD-like observability is required. ASTRID falls ≥2 dex short of LRD counts even with gas-enshrouded SEDs. BRAHMA, which has overmassive BHs, reaches ~2x10^-4 Mpc^-3, but only with a duty cycle near unity. DELPHI needs 10–100x more gas accretion than pre-JWST calibrations. One model prediction falls ~350x short of cosmic-noon LRDs. The z~8 BHMF needs heavy seeds or super-Eddington growth.

### Cited Findings
- **Habouzit et al. 2025: arXiv:2405.05319**. Compares Illustris, TNG50, TNG100, TNG300, Horizon-AGN, EAGLE, SIMBA, Astrid and BlueTides (z ≥ 6.5 only), assuming no obscured fraction.
  - "Some simulations produce more AGN than discovered so far, some others produce a similar abundance or even fewer AGN" in the JWST L_bol range.
  - Simulated populations diverge most at L_bol ~ 10^44 erg/s, by more than a dex.
  - Horizon-AGN, Illustris and TNG produce more bright AGN (≥ 10^44.5 erg/s), which eases the tension.
  - Astrid can fall below the constraints at ≥ 10^44.5 erg/s with f_Edd ≥ 0.1.
  - In the BH mass function at z = 4, Illustris, EAGLE and Astrid fall short of the observed candidates. Discrepancies are within 1 dex at log M_BH ≥ 8 and exceed 1 dex at lower masses.
  - [arXiv:2405.05319](https://arxiv.org/abs/2405.05319); [HTML](https://arxiv.org/html/2405.05319v2)
- **LaChance et al. 2025a (ASTRID LRDs): arXiv:2505.20439**. Only 17 ASTRID galaxies at 5 ≤ z ≤ 8 meet LRD colour and size cuts. They are massive (M* ≥ 10^9.7, M_BH ≥ 10^6.8 Msun) and bright (F444W 23.5–25.5). Most of the highest-Eddington BHs are not LRDs because the host dust is insufficient. — [arXiv:2505.20439](https://arxiv.org/abs/2505.20439)
- **LaChance et al. 2025b (ASTRID vs BRAHMA): arXiv:2512.13957**.
  - BRAHMA, with overmassive BHs, gives Φ ~ 2x10^-4 Mpc^-3 if all AGN are gas-enshrouded, close to the observed abundance. This "implies an effective gas-enshrouded duty cycle approaching unity, which is not predicted by current theoretical models".
  - BRAHMA has a deficit of M_BH ≲ 10^7 Msun LRDs.
  - In ASTRID the LRD abundance remains ≳2 dex below observations.
  - [arXiv:2512.13957](https://arxiv.org/abs/2512.13957)
- **LaChance et al. 2026 (AMBRA): arXiv:2609.26999**. LRD density falls more steeply from z = 5 to 8 than observed, so LRDs are underproduced beyond z~6. Adding unresolved variability flattens the decline. LRD lifetimes are ~3–300 Myr (~30 Myr for low mass, ~100 Myr for high mass). — [arXiv:2609.26999](https://arxiv.org/abs/2609.26999)
- **Cáceres-Burgos et al. 2025 (DELPHI SAM): arXiv:2511.20414**.
  - States that JWST AGN at z = 4–9 "surpass by 10 to 100 times the extrapolated bolometric and UV LFs".
  - Recalibrated to JWST, DELPHI matches the z = 6 bolometric LF only if BHs "accrete 10–100 times more gas than in previous works calibrated to pre-JWST data".
  - It still underpredicts the bright end (10^45.5 erg/s) at z = 7 by 1–3.2 dex and overpredicts at z = 5 by 0.22–1.6 dex.
  - [arXiv:2511.20414](https://arxiv.org/abs/2511.20414)
- **Loiacono et al. 2026 (J1030/EIGER): arXiv:2606.30253**. At cosmic noon, n_LRD = 3.4 (+5.6/-2.4) x10^-5 Mpc^-3 for L_bol ≳ 3x10^44 erg/s. That is "a factor of ~350 larger than recent model predictions". The abstract does not name the model. — [arXiv:2606.30253](https://arxiv.org/abs/2606.30253)
- **Taylor et al. 2026: arXiv:2610.37564**. The z~8 BHMF "requires heavy (10^5 Msun) seeds or super-Eddington accretion onto light or intermediate mass seeds to match its normalization" when compared with cosmological simulations. — [arXiv:2610.37564](https://arxiv.org/abs/2610.37564)
- **Taylor et al. 2024: arXiv:2409.06772**. The z~5 BHMF agrees with SC-SAM, CAT (Trinca, Eddington-limited) and FLARES. Li et al. and Jeon et al. are "in the right ballpark". The Trinity BLAGN-only curve is offset by 1–2 dex. — [HTML](https://arxiv.org/html/2409.06772v2)
- **Kokorev et al. 2024: arXiv:2401.09981**. The lower-limit z~5 BHMF is consistent with EAGLE and DELPHI. — [HTML](https://arxiv.org/html/2401.09981v4)
- **Kocevski et al. 2024: arXiv:2404.03576**. LRD UV LF shows "fair agreement" with a semi-analytic BH growth model calibrated to bright quasars (their ref. 80; name not extracted). — [HTML](https://arxiv.org/html/2404.03576v3)
- **Porras-Valverde et al. 2025 (SAM suite): arXiv:2504.11566**. Most physics-based SAMs agree with JWST BLAGN BHMF at z = 4–5. Only Dark Sage, which allows super-Eddington accretion, produces a "knee" at L_bol ~ 10^46 erg/s consistent with LRDs at z = 5–6 if their light is all AGN. — [arXiv:2504.11566](https://arxiv.org/abs/2504.11566)
- **FLARES (Arts et al. 2024): arXiv:2412.05946**. Under the starburst interpretation, FLARES overestimates the number density of galaxies at LRD-like stellar masses "by several orders of magnitude". This tests the stellar, not the AGN, hypothesis. — [arXiv:2412.05946](https://arxiv.org/abs/2412.05946)
- **Obelisk (Volonteri et al. 2024): arXiv:2408.12854**. Colour-selected LRDs arise only when a luminous AGN is moderately attenuated. They have high Eddington ratios (possibly super-Eddington) and/or high M_BH/M*. — [arXiv:2408.12854](https://arxiv.org/abs/2408.12854)
- **L-GalaxiesBH (Herrero-Carrión et al. 2025): arXiv:2511.10725**. LRD selection on a mock NIRCam sky yields an LRD fraction peaking at 40% (~10^-4 Mpc^-3) at z~4, mixing galaxies and AGN. LRD BHs (~10^6.5 Msun) are lighter than non-LRD BHs. — [arXiv:2511.10725](https://arxiv.org/abs/2511.10725)
- **FIRE-2 (Marszewski et al. 2026): arXiv:2601.22213**. Torque-driven and free-fall accretion models overpredict low-luminosity AGN relative to observations. The fix proposed is Eddington-luminosity-limited, super-Eddington BHs with M_BH ≳ 2x10^5 Msun in M* ≳ 2x10^7 Msun hosts. — [arXiv:2601.22213](https://arxiv.org/abs/2601.22213)
- **Lumina RHD simulation (Shen et al. 2026): arXiv:2605.24112**. Run in a (500 cMpc)^3 box, it reproduces LRD LFs and clustering with an empirical mapping: BHs with M_BH ≤ 10 M_seed ~ 10^7 Msun are in the LRD phase with a 30% duty cycle. It also needs 0.3 dex L_bol scatter for the QLF bright end. — [arXiv:2605.24112](https://arxiv.org/abs/2605.24112)
- **AESOPICA/FABLE (Koudmani et al. 2026): arXiv:2607.26177**. Runs twelve 60 cMpc boxes varying M_seed = 10^2–10^5 Msun, accretion efficiency (including super-Eddington bursts) and SN feedback. "The bulk of the JWST AGN population can be assembled from any seed mass provided the accretion efficiency is high". Broad-line selection reproduces the apparent overmassiveness. — [arXiv:2607.26177](https://arxiv.org/abs/2607.26177)
- **CAT SAM (Schneider et al. 2023): arXiv:2305.12504**. JWST BH luminosities are better reproduced by the super-Eddington model. **Trinca et al. 2026: arXiv:2602.22305**: with super-Eddington, X-ray-weak modelling, BLAGN masses become ~10^6–10^7 Msun at f_Edd ≫ 1, consistent with or below local M_BH–M* relations. — [arXiv:2305.12504](https://arxiv.org/abs/2305.12504); [arXiv:2602.22305](https://arxiv.org/abs/2602.22305)
- **Chon et al. 2026: arXiv:2601.04955**. Proto-cluster radiation-hydrodynamic zooms form ~10^6 Msun heavy seeds that grow super-Eddington to ~3x10^7 Msun by z≈8 with LRD-like broad Hα. This is a zoom, so it does not constrain abundance. — [arXiv:2601.04955](https://arxiv.org/abs/2601.04955)
- **Roberts et al. 2026 (empirical): arXiv:2601.23250**. Space densities are "roughly an order of magnitude above pre-JWST estimates". They can be reproduced either by a highly elevated M_BH–M* relation with a low duty cycle, or by a moderate one with a higher duty cycle. The Soltan argument favours relations only modestly above local. — [arXiv:2601.23250](https://arxiv.org/abs/2601.23250)

### Inferences
- The claim that "simulations underpredict JWST AGN" is not uniform. For raw bolometric LFs and the BHMF at z~5, several sims and SAMs match or overpredict. The robust underprediction is of LRD-like (compact, red, AGN-dominated) systems: ASTRID ≥2 dex short, AMBRA short at z > 6, and BRAHMA matching only with a duty cycle near 1. It also appears at the bright end at z ≳ 7 (DELPHI 1–3.2 dex) and in the z~8 BHMF normalization.
- For a SWIFT-style boosted run, the most direct literature comparison points are: BRAHMA at ~2x10^-4 Mpc^-3 with a gas-enshrouded duty cycle near 1, ASTRID ≥2 dex below, and Taylor+2024/2026 BHMFs.

### Gaps
- No paper was found that directly compares IllustrisTNG or EAGLE LRD-selected number densities with a single quoted factor, beyond Habouzit+2025's qualitative per-simulation statements.
- The model behind Loiacono+2026's "factor ~350" was not identified (abstract only).
- No Horizon-AGN-specific LRD abundance paper was located. CAT and Trinca have no dedicated LRD-abundance paper beyond the BHMF agreement in Taylor+2024.
- Rate limiting on the arXiv API stopped some planned searches, for example for DELPHI papers by Dayal et al. on primordial seeds (arXiv:2407.07162 and arXiv:2506.08116 appeared in search listings; titles were seen, abstracts not read).

## Q3. Redshift evolution of LRD abundance, duty cycles and lifetimes

### Takeaway
LRD abundance is roughly flat at ~10^-4.5 cMpc^-3 across z~4.5–8, possibly rising toward z~6–8. It then drops at z ≲ 4: ~10^-5.3 at z~3 and 6.8x10^-7 at z~2.3, a factor ~35 below the z = 4–8 plateau (Ma+2026). This decline is disputed by deeper, less colour-extreme selections (Loiacono+2026: no evolution at L_bol ≳ 3x10^44; Rinaldi+2026: selection-driven trends). Clustering gives duty cycles from ~0.4% (lifetime ~4 Myr) to tens of percent, and simulations give LRD phase lifetimes of ~3–300 Myr.

### Cited Findings
- Kocevski+2024: the redshift distribution rises toward z < 8, with median z~6.4, and "undergoes a rapid decline at z~4.5". 82% of optically red, low-z sources are removed by the UV colour cut, not by size. — [arXiv:2404.03576](https://arxiv.org/abs/2404.03576); [HTML](https://arxiv.org/html/2404.03576v3)
- Ma et al. 2025b: for M_5500 < -22.5, n declines from ~10^-4.5 (z > 4) to ~10^-5.3 (2.7 < z < 3.7) to ~10^-5.7 cMpc^-3 (1.7 < z < 2.7). — [arXiv:2504.08032](https://arxiv.org/abs/2504.08032)
- Ma et al. 2026 (HSC-SSP, ~20 deg^2, spectroscopic purity calibration): n ≈ 6.8x10^-7 cMpc^-3 at 2.10 < z < 2.55. That is "nearly a factor of 35 decrease from their flat number density evolution at 4 ≲ z ≲ 8" in JWST spectroscopic surveys. The LF knee stays at M_5500 ≈ -22 across 2 < z < 5. — [arXiv:2611.26685](https://arxiv.org/abs/2611.26685)
- Loiacono et al. 2026: no significant evolution in LRDs with L_bol ≳ 3x10^44 erg/s at z > 2. The drop seen elsewhere may reflect sampling only the bright end. — [arXiv:2606.30253](https://arxiv.org/abs/2606.30253)
- Rinaldi et al. 2026 (JADES, 412 LRDs, z≈2–11, ≈350 arcmin^2): classic extreme colour cuts capture ≲25% of the population. Demographic trends are "strongly driven by selection biases". — [arXiv:2604.07138](https://arxiv.org/abs/2604.07138)
- Euclid Q1: the candidate UV LF rises toward z = 1.5–2.5, contrary to JWST, but robust IRAC-detected candidates show less evolution. — [arXiv:2503.15323](https://arxiv.org/abs/2503.15323)
- Inayoshi 2025: the LRD occurrence rate emerges around z~6–8, declines sharply at z < 4, and follows a log-normal distribution. Proposal: the first one or two AGN episodes of new seeds appear as LRDs. This yields AGN abundance ∝ (1+z)^-5/2 over 0 < z < 5, and an analytic LRD n(z) is provided. — [arXiv:2503.05537](https://arxiv.org/abs/2503.05537)
- Pacucci & Loeb 2025: LRDs come from the lowest ~1% spin halos, which reproduces abundance, size, and an "LRD era" at 4 < z < 8 (rare at z < 4, faint at z > 8). — [arXiv:2506.03244](https://arxiv.org/abs/2506.03244)
- Arita et al. 2024 (27 JWST BLAGN at 5 < z < 6, cross-correlation): log M_halo ≈ 11.5 h^-1 Msun, duty cycle f_duty = 0.37 (+0.19/-0.15)%, lifetime ~4x10^6 yr. — [arXiv:2410.08707](https://arxiv.org/abs/2410.08707)
- Zhuang et al. 2025: BLAGN bias 3.3 (+2.9/-2.0), halos of a few x10^11 h^-1 Msun at z~4.5. LRD bias appears "too large to be compatible with their space density", which suggests small-scale excess clustering. — [arXiv:2505.20393](https://arxiv.org/abs/2505.20393)
- Pizzati et al. 2025: the obscured:unobscured ratio (≈20:1 at z≈4, ≈2300:1 at z≈7) is incompatible with the UV-luminous quasar duty cycle at z≈4–6. Either L_bol is overestimated or LRDs follow different scaling relations. — [arXiv:2409.18208](https://arxiv.org/abs/2409.18208)
- Guo et al. 2024: the abundance requires an AGN duty cycle of ~10%. — [arXiv:2409.19205](https://arxiv.org/abs/2409.19205)
- Pacucci et al. 2023: BHs are overmassive by 10–100x at z = 4–7 and imply 5–15x more BHs with M_BH ≲ 10^6.5 Msun than the local relation predicts. They are undetected partly because of duty cycles of 1–10%. — [arXiv:2308.12331](https://arxiv.org/abs/2308.12331)
- Lifetimes in simulations: AMBRA gives ~3–300 Myr ([arXiv:2609.26999](https://arxiv.org/abs/2609.26999)). Lumina needs an LRD-phase duty cycle of 30% for M_BH ≤ 10^7 Msun ([arXiv:2605.24112](https://arxiv.org/abs/2605.24112)). BRAHMA needs a gas-enshrouded duty cycle near 1 ([arXiv:2512.13957](https://arxiv.org/abs/2512.13957)).

### Inferences
- The duty-cycle estimates span about 2 dex: ~0.4% from Arita clustering, ~10% from Guo abundance matching, 30% in Lumina, and ~1 in BRAHMA. They depend strongly on the assumed host halo mass, so a simulation's LRD duty cycle and host-halo masses (~10^11–10^11.5 Msun) are both useful diagnostics.

### Gaps
- Matthee et al. clustering/duty-cycle papers (2024–2025) and Pizzati et al. 2025 measured clustering were not located or verified in this session.
- There is no consensus on whether the z < 4 decline is physical or a selection effect. Ma+2026 and Loiacono+2026 directly conflict on this.

## Q4. BH mass density / accreted mass density implications (Soltan-type arguments)

### Takeaway
Taken at face value (dust-reddened AGN, standard bolometric corrections), LRDs imply a BH accretion rate density of ~10^-4 Msun/yr/cMpc^3, non-evolving from z~2–9. This overshoots the BH mass density at z~4–5 unless radiative efficiency is about 2x the canonical 0.1 (Inayoshi & Ichikawa 2024). Models with lower L_bol (black-hole envelope, binary BHs, A_V ≲ 1) bring LRD demographics back into line with Soltan. Separately, unobscured quasars account for less than 10% of z~6 BH mass growth (Jahnke 2024).

### Cited Findings
- Inayoshi & Ichikawa 2024 (ApJL 973, L49): arXiv:2402.14706. The BHAD from the LRD LF is "remarkably higher" than from X-ray and IR surveys, and the BH growth rate increases beyond z~6. Matching cumulative accreted mass to the BHMF-integrated BH mass density at z≈4–5 requires radiative efficiency doubled from 10%, significant at >3σ. This implies rapid spins at ~96% of maximal (prolonged coherent accretion). — [arXiv:2402.14706](https://arxiv.org/abs/2402.14706)
- Akins et al. 2024: the AGN interpretation implies a non-evolving BHAD of ~10^-4 Msun/yr/Mpc^3 from z~2–9, about 10x the scaled SFRD and orders of magnitude above X-ray extrapolations. — [arXiv:2406.10341](https://arxiv.org/abs/2406.10341)
- Taylor et al. 2026: the BHAD at z~8 from broad-Hβ LRDs is 4.8 (+5.8/-2.6) x10^-7 Msun/yr/Mpc^3, which disagrees with earlier X-ray models. — [arXiv:2610.37564](https://arxiv.org/abs/2610.37564)
- Jahnke 2024: at z = 6 the integrated growth from UV-luminous quasars is at least 10x below the BH mass density inferred from stellar mass functions and JWST scaling relations, so more than 90% of early growth is obscured or low-efficiency. This would remove the need for heavy seeds. — [arXiv:2411.03184](https://arxiv.org/abs/2411.03184)
- Umeda et al. 2025 (black-hole envelope reanalysis of ~400 COSMOS-Web LRDs): L_bol drops by ≳1–2 orders of magnitude. The revised LF, BHAD and BHMF "become consistent with those of AGNs at z<5", and the excess M_BH/M* becomes modest. — [arXiv:2512.04208](https://arxiv.org/abs/2512.04208)
- Inayoshi et al. 2025 (binary-BH model): requiring only A_V ≲ 1 mag resolves the overestimated luminosities and "alleviat[es] a tension with the so-called Soltan argument". — [arXiv:2505.05322](https://arxiv.org/abs/2505.05322)
- Wang, J.-M. et al. 2025: by the Soltan argument, LRD central BHs should be ≲10^6 Msun. They propose embedded stellar-mass BHs. — [arXiv:2511.09278](https://arxiv.org/abs/2511.09278)
- Roberts et al. 2026: through the Soltan argument, consistency across tracers at z~5.5 favours M_BH–M* relations only modestly above local. Extreme normalizations need a weakly evolving LF at z > 5.5. — [arXiv:2601.23250](https://arxiv.org/abs/2601.23250)
- Trinca et al. 2026: super-Eddington, X-ray-weak solutions give lower masses (~10^6–10^7 Msun), mitigating the overmassive and overabundant mass budget. — [arXiv:2602.22305](https://arxiv.org/abs/2602.22305)
- On reionization, estimates of the faint-AGN contribution range from minor (Matthee+2024; Greene+2024) to up to ~50% at z~6 (Harikane+2023) to 31–75% (Singha et al. 2025). — [arXiv:2510.26990](https://arxiv.org/abs/2510.26990)

### Inferences
- The "overabundance problem" is mainly a problem of luminosity and mass calibration. If LRD L_bol and M_BH are overestimated by 1–2 dex (envelope, super-Eddington, or low-A_V models), both the Soltan tension and much of the simulation gap shrink. If not, simulations need high radiative efficiency or spin, or much more early accretion (DELPHI: 10–100x more gas). For a simulation with boosted super-Eddington accretion, comparing the integrated ρ_BH(z) and BHAD(z) with these numbers is an independent check alongside number counts.

### Gaps
- An explicit numerical ρ_BH(z~5) value from Inayoshi & Ichikawa 2024 was not extracted (abstract only).
- No source was found that cleanly separates LRD-only from all-BLAGN contributions to ρ_BH.
