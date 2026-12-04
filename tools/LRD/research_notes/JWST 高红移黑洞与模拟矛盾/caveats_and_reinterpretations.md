# Caveats and reinterpretations: is the JWST high-z BH / LRD tension with theory overstated?

Verification legend:
- **[V-abs]**: arXiv ID, first author, date and title checked against the arXiv API record or abstract page, and the quantitative claims come from the abstract.
- **[V-snip]**: ID seen in search results and the arXiv HTML link, but the numbers come from search snippets only, not the full abstract.
- **[UNVERIFIED]**: no arXiv ID could be confirmed.

Research date: 2026-12-04. The arXiv export API rate-limited (HTTP 429) part-way through, so some later items are [V-snip].

## 1. Selection / Lauer bias: are overmassive BHs a selection artifact?

### Takeaway
The literature is split. Selection-aware forward models range from "the offset is mostly bias" (Li+2024; Ziparo+2026: the mean relation is local-like and only the scatter is larger, 0.63 dex) to "the offset is real, 1–2 dex" (Pacucci+2023; Jones+2025, with the relation >3σ above local and 0.9 dex scatter). The result depends on the assumed intrinsic scatter and on the selection model.

### Cited Findings
- **Volonteri, Habouzit & Colpi 2023 (arXiv:2212.04710, MNRAS, doi:10.1093/mnras/stad499) [V-abs].** In z>9 JWST galaxies, MBHs that follow the scaling relations are fainter than the host starlight and undetectable in color selection, X-ray and radio. Only MBHs that are overmassive and accreting at high Eddington ratios are detectable. A detection therefore does not rule out lighter seeds. This is an early theoretical statement of the detectability bias. — [arXiv:2212.04710](https://arxiv.org/abs/2212.04710)
- **Li, Silverman et al. 2024 (arXiv:2403.00074, "Tip of the iceberg") [V-abs].** Statistical modelling shows that the coupled effect of selection biases (finite detection limit, plus the requirement to detect broad lines) and the measurement uncertainties in M_BH and M★ "can in fact largely account for" the reported offset and flattening toward the upper envelope of the local relation, even at M_BH < 10^8 M☉. After bias correction, the relation implies a large hidden population of BHs with log M_BH ≲ 5. — [arXiv:2403.00074](https://arxiv.org/abs/2403.00074)
- **Counterpoint: Pacucci et al. 2023 (arXiv:2308.12331) [V-abs].** Finds a high-z relation log M• = −2.43±0.83 + 1.06±0.09 log M★, which deviates from local at >3σ. BHs are overmassive by about 10–100× (1–2 dex), and the authors state this "is not due to a selection effect." — [arXiv:2308.12331](https://arxiv.org/abs/2308.12331)
- **Counterpoint: Jones et al. 2025 (arXiv:2510.07376, "Big Black Holes in Little Red Dots") [V-abs].** Sample of 70 broad-line AGN at 3<z<7 from CEERS, JADES and RUBIES, about 43% of them LRDs. The Bayesian forward model includes selection effects. Results:
  - 50 of the 70 sources sit 1–2 dex above local AGN, and the relation is >3σ above local.
  - Intrinsic scatter is 0.9 dex.
  - M_BH/M★ rises by 2.3 dex from z≈3.5 to 6.5.
  - LRD hosts are about 1 dex less massive than non-LRD hosts.
  — [arXiv:2510.07376](https://arxiv.org/abs/2510.07376)
- **Ziparo, Carniani, Gallerani & Trefoloni 2026 (arXiv:2603.04358, "A Selection Aware View…") [V-abs].** The forward model builds broad-Hα detectability into a truncated likelihood. Fit: log M_BH = −4.06(+0.50/−0.51) + 1.17±0.06 log M★, with slope and normalization consistent with local relations. Intrinsic scatter is 0.63(+0.14/−0.11) dex, much larger than local. "The primary evolution of the relation occurs in its dispersion rather than in its mean normalization." The sample is small (about 20 JADES objects, from a search snippet). — [arXiv:2603.04358](https://arxiv.org/abs/2603.04358)
- **SHELLQs-JWST quasars at z>6 (arXiv:2507.23066) [V-snip].** Consistent with a non-evolving intrinsic relation with a dispersion of about 0.80 dex. — [arXiv:2507.23066](https://arxiv.org/pdf/2507.23066)
- **arXiv:2605.30414 [V-snip].** For non-LRD AGN, M_BH/M★ is about 1 dex elevated at z≳4.5 and consistent with local at z≲3.5. LRDs show a flat ratio over time. — [arXiv:2605.30414](https://arxiv.org/pdf/2605.30414)

### Inferences
- What changes between camps is the intrinsic scatter. A local-like mean with σ≈0.6–0.9 dex, combined with Lauer bias, reproduces the observed "overmassive" points. Simulations should therefore be compared on scatter and upper envelope, not on the mean relation alone.
- Pacucci+2023 and Jones+2025 both use virial masses. If the virial masses are biased (section 2), their offsets shrink accordingly.

### Gaps
- No verified "Zhang+" Lauer-bias paper was found. A separate Silverman-group 2025 follow-up could not be confirmed with an arXiv ID.
- No paper was found that gives a single dex shift "due to selection alone" that is comparable across studies. Li+2024 states the effect qualitatively ("largely account for").

## 2. Are broad-line virial BH masses overestimated?

### Takeaway
The claimed mass overestimates range from a factor of about 3 (Pacucci & Narayan) to about 1 dex (Lupi+2024) to about 2 dex (Rusakov+2025, electron scattering; Naidu+2025, "orders of magnitude"). The strongest counter-evidence is a direct dynamical mass of 5×10^7 M☉ in Abell2744-QSO1 that matches its virial estimate, together with multi-line tests that rule out dominant electron scattering. As of late 2026 this question is still open.

### Cited Findings
- **Rusakov et al. 2025 (arXiv:2503.16595, "Little red dots as young supermassive black holes in dense ionized cocoons") [V-abs].** Broad lines in the best JWST spectra are broadened by electron scattering around a narrow intrinsic core. The narrow cores imply M_BH ≈ 10^5–10^7 M☉, "two orders of magnitude lower than previous estimates." The BHs accrete near Eddington inside a dense ionized cocoon, with "very mild neutral outflows." The cocoon explains the weak X-ray and radio emission. — [arXiv:2503.16595](https://arxiv.org/abs/2503.16595)
- **Lupi et al. 2024 (arXiv:2406.17847, "Size matters", A&A 689, A128) [V-abs].** Near or above the Eddington limit, mass uncertainties grow to "up to an order of magnitude." The data mildly prefer lower masses and higher accretion rates, which moves the objects toward the local relations. — [arXiv:2406.17847](https://arxiv.org/abs/2406.17847)
- **Trinca, Lupi, Haardt & Madau 2026 (arXiv:2602.22305, "You can't see me", A&A 710, A289) [V-abs].** A joint fit of broad lines and Chandra non-detections gives bimodal posteriors. The strongly preferred solution for nearly all objects is low-mass BHs (10^6–10^7 M☉) at f_Edd ≫ 1. Their masses are "consistent with, or lower than, local M_BH–M★ relations." The abstract gives no single numerical correction factor. — [arXiv:2602.22305](https://arxiv.org/abs/2602.22305)
- **Pacucci & Narayan 2024 (arXiv:2407.15915) [V-abs].** Mildly super-Eddington accretion (1.4<f_Edd<4) explains 50% of LRDs if their "masses are overestimated by a mere factor of ∼3." See section 5 for details. — [arXiv:2407.15915](https://arxiv.org/abs/2407.15915)
- **Naidu et al. 2025 (arXiv:2503.16596, "Black Hole Star", MoM-BH*-1) [V-abs].** Masses in LRDs "may be over-estimated by orders of magnitude." Two reasons: the BH* is dust-free, so the steep dust corrections usually applied are wrong, and the line physics departs from the assumptions behind the scaling relations. — [arXiv:2503.16596](https://arxiv.org/abs/2503.16596)
- **Greene et al. 2025 (arXiv:2509.05434, "What you see is what you get") [V-abs].** Empirical L_bol/L_5100 ≈ 5, about half the standard AGN value, with more than half of L_bol emerging in the rest-frame optical. Inferred L_bol drops by about 10× relative to published values. This points to BHs of about 10^5–10^7 M☉ in hosts of about 10^8 M☉. — [arXiv:2509.05434](https://arxiv.org/abs/2509.05434)
- **King 2024 (MNRAS 531, 550) and King 2024b (arXiv:2410.16970, "Joining the Dots", accepted to MNRAS) [2410.16970 V-abs; the 2024 MNRAS paper's arXiv ID is UNVERIFIED].** In King's model, a super-Eddington mass supply (50–100× Eddington) is partly expelled. The result is tightly collimated emission, little detectable X-ray emission, a Compton-thick appearance, and "no easily detectable sign of outflows." The 2410.16970 abstract does not itself claim a mass overestimate. Other papers (e.g. Trinca+2026) cite King 2024 as arguing that super-Eddington flows bias BLR emission and inflate masses. — [arXiv:2410.16970](https://arxiv.org/abs/2410.16970); citation context in [arXiv:2602.22305](https://arxiv.org/html/2602.22305v1)
- **Counter-evidence: Juodžbalis et al. 2025 (arXiv:2508.21748) [V-abs].** Direct dynamical BH mass in the lensed LRD Abell2744-QSO1 at z=7.04. The Keplerian rotation curve gives a point mass of 5×10^7 M☉, consistent with the virial Balmer-line estimate and inconsistent with a nuclear star cluster. M_BH/M★ > 2 (a "naked" BH). — [arXiv:2508.21748](https://arxiv.org/abs/2508.21748)
- **Counter-evidence: Juodžbalis et al. 2025 (arXiv:2504.03551, JADES census; MNRAS 2026) [V-abs].** 34 type-1 AGN at 1.5<z<9 with M_BH 10^6–10^9 M☉ and L/L_Edd generally below 0.5. They are overmassive in M_BH–M★ but consistent with the local M_BH–σ★ relation. The electron- and Balmer-scattering scenarios are "untenable on multiple grounds," and there is "no evidence that black hole masses are overestimated by orders of magnitude." — [arXiv:2504.03551](https://arxiv.org/abs/2504.03551)
- **Counter-evidence: Brazzini et al. 2025 (arXiv:2507.08929) [V-abs].** In the brightest known LRD (z=2.26, the "Rosetta Stone"), Hα, Hβ and Paβ have different profiles. No exponential electron-scattering model fits all three with plausible parameters, so dominant electron scattering is ruled out for this object. — [arXiv:2507.08929](https://arxiv.org/abs/2507.08929)
- **Review: Übler 2026 (arXiv:2610.18263, "Massive black holes in the first billion years with JWST") [V-abs, title and author only].** The abstract does not state a position on mass bias. Per a search summary, the review says several lines of evidence suggest single-epoch masses are systematically overestimated in LRDs, but the statistics are limited. — [arXiv:2610.18263](https://arxiv.org/abs/2610.18263)
- **arXiv:2603.22277, "Little Red and Blue Dots: simply stratified Broad Line Regions" [V-snip].** Revisits exponential line wings in a stratified-BLR picture. — [arXiv:2603.22277](https://arxiv.org/pdf/2603.22277)

### Inferences
- A defensible range for simulation calibration: virial masses may be biased high by about 0.5 dex (factor 3) to 1 dex in typical LRDs. The 2-dex electron-scattering claim is contested. QSO1 shows that at least some LRD BHs are genuinely overmassive (M_BH/M★ > 2).
- Even the papers that lower the masses keep near-Eddington or super-Eddington accretion. Lower masses therefore strengthen the case for a high-f_Edd LRD phase rather than removing it.

### Gaps
- The King 2024 MNRAS paper (MNRAS 531, 550) could not be matched to an arXiv ID within the call budget.
- No independent dynamical masses beyond QSO1 were found.

## 3. Host stellar masses: are they over- or underestimated?

### Takeaway
Early stellar-only SED fits gave extreme masses (10^10–10^11 M☉ at r_e ~ 40–100 pc). Two developments push host masses down, often to ~10^8–10^9 M☉ or less, which makes M_BH/M★ larger rather than smaller:
- MIRI data and gas-absorption (BH*) models attribute the Balmer break to dense gas rather than evolved stars.
- Dynamical mass limits cap the stellar mass.

### Cited Findings
- **Williams et al. 2023 (arXiv:2311.07483) [V-abs].** Adding 7 MIRI bands lowers stellar masses by a median of 0.6 dex for log M★>10, and SFRs by about 10× for SFR>100 M☉/yr. LRDs show a stellar 1.6 μm bump with no dominant hot dust. — [arXiv:2311.07483](https://arxiv.org/abs/2311.07483)
- **Pérez-González et al. 2024 (arXiv:2401.08782) [V-abs].** 31 SMILES LRDs with median log M★ = 9.4 (quartiles 9.1–9.7). The authors interpret LRDs mostly as compact starbursts (ages 5–10 Myr, A(V)>10 in the cores) with some obscured AGN. Number density is 10^−4.0±0.1 Mpc^−3, 14±3% of galaxies at similar mass. — [arXiv:2401.08782](https://arxiv.org/abs/2401.08782)
- **Wang et al. 2024 (arXiv:2403.02304, RUBIES-BLAGN-1) [V-abs].** Joint galaxy+AGN Prospector fit:
  - M★ ~ 10^9 M☉, plus an AGN with A_V ≳ 3.
  - No hot torus emission is found.
  - M_BH ~ 10^8 M☉ from Paschen and Hα lines.
  - The ionized outflow carries up to about 1% of L_AGN in kinetic power.
  (Note: the user's prompt cited a "Wang+2024 evolved stellar populations" paper. 2403.02304 is the RUBIES LRD paper, not that one.) — [arXiv:2403.02304](https://arxiv.org/abs/2403.02304)
- **Baggen et al. 2024 (arXiv:2408.07745) [V-abs].** Three Balmer-break LRDs have r_e ~ 100 pc. If the AGN contributes little light, M★ ~ 10^10–10^11 M☉, and the implied stellar velocity dispersion of about 1500 km/s matches the Hβ widths. Some broad lines could therefore be galaxy kinematics with no AGN, though the AGN interpretation "remains viable." — [arXiv:2408.07745](https://arxiv.org/abs/2408.07745)
- **Ji et al. 2025 (arXiv:2501.13082, BlackTHUNDER QSO1) [V-abs].** The narrow-line dispersion gives M_dyn < 4×10^8 M☉, so stars contribute ≤10% of the optical continuum. The Balmer break is fit by an AGN continuum absorbed by gas at n_H ~ 10^10 cm^−3. The BH is overmassive relative to both the stellar mass and the dynamical mass. — [arXiv:2501.13082](https://arxiv.org/abs/2501.13082)
- **de Graaff et al. 2025 (arXiv:2503.16600, "The Cliff"; the published title is "A remarkable Ruby…") [V-abs].** z=3.55, with a Balmer break twice as strong as any previous high-z source. The formal stellar fit (M★ ~ 10^10.5, r_e ~ 40 pc) would imply stellar collisions roughly monthly, and evolved stars cannot reproduce the spectrum. The data favor dense-gas absorption (BH*) and an intrinsically red continuum over strong dust reddening. — [arXiv:2503.16600](https://arxiv.org/abs/2503.16600)
- **Inayoshi & Maiolino 2025 (arXiv:2409.07805) [V-abs].** At least about 20% of JWST AGN show Balmer absorption, which requires gas at ≳10^9 cm^−3. Gas at 10^9–10^11 cm^−3 produces a non-stellar Balmer break, which resolves the extreme M★ and density problem. — [arXiv:2409.07805](https://arxiv.org/abs/2409.07805)
- **Inayoshi & Ichikawa 2024 (arXiv:2402.14706) [V-abs].** Derives an upper bound on LRD host M★ from the available baryonic reservoir in ΛCDM, and hence a lower bound on M_BH/M★ that exceeds local values. — [arXiv:2402.14706](https://arxiv.org/abs/2402.14706)

### Inferences
- The host-mass revisions cut both ways. Removing the stellar Balmer break lowers M★, which raises M_BH/M★. Combined with lower BH masses from section 2, the net offset could remain at about +1 dex. Whether the tension is "overstated" therefore depends on which correction is applied.

### Gaps
- No single paper reports a population-level M★ correction in dex for LRDs under BH* models. Individual objects (QSO1, The Cliff) suggest stars contribute ≲10% of the optical light.

## 4. LRDs as "black hole stars" / dense gas envelopes, and implications for feedback

### Takeaway
A 2024–2026 consensus model is converging on an accreting BH embedded in a dense (n ~ 10^9–10^11 cm^−3), nearly dust-free, optically thick gas envelope. The envelope produces the Balmer break and absorption, the V-shaped SED, the weak X-rays and the absence of hot dust. Several of these papers explicitly argue that outflows and feedback are confined or trapped during this phase, which directly supports a confined-feedback "LRD phase" in a simulation.

### Cited Findings
- **Naidu et al. 2025 (arXiv:2503.16596) [V-abs].** MoM-BH*-1 at z≈7.76 (660 Myr after the Big Bang). Extremely dense, turbulent, dust-free gas forms an "atmosphere" around the SMBH. The authors suggest this is a configuration for rapid super-Eddington growth, and the BH* dominates nearly all of the light. — [arXiv:2503.16596](https://arxiv.org/abs/2503.16596)
- **de Graaff et al. 2025 (arXiv:2503.16600) [V-abs]:** see section 3. The authors suggest a super-Eddington accreting BH, or possibly (super)massive stars.
- **Ji et al. 2025 (arXiv:2501.13082) [V-abs]:** gas at n_H ~ 10^10 cm^−3, nearly dust-free. **Ji et al. 2025 (arXiv:2507.23774, "Lord of LRDs") [V-abs]:** a local LRD at z=0.1 (SDSS J102530.29+140207.3) has a G/K-giant-like continuum and deep low-ionization absorption. NuSTAR confirms extreme X-ray weakness, possibly from Compton-thick gas with N_H > 10^24 cm^−2. — [arXiv:2501.13082](https://arxiv.org/abs/2501.13082); [arXiv:2507.23774](https://arxiv.org/abs/2507.23774)
- **Kido et al. 2025 (arXiv:2505.06965, "Black Hole Envelopes in LRDs") [V-abs]. This is the most directly relevant paper for confined feedback.**
  - Super-Eddington discs drive strong outflows that "would disrupt the LRDs themselves unless confined," which the authors call a general feedback problem for overmassive BHs.
  - Their solution is a massive, optically thick envelope that "gravitationally confines the outflow, making any outflow a no-go."
  - The envelope radiates near Eddington and is fed by ISM infall of about 1 M☉/yr.
  - The photosphere is at T ≈ 5000–7000 K (near the Hayashi limit) and r ~ 0.01 pc, which matches year-scale variability.
  - The envelope "regulates feedback" and acts as a reservoir that sustains rapid growth.
  — [arXiv:2505.06965](https://arxiv.org/abs/2505.06965)
- **Begelman & Dexter 2025 (arXiv:2507.09085, "LRDs as late-stage quasi-stars") [V-abs].** A BH accretes super-Eddington from a massive envelope, with M_BH ≳ 10% of the total. Properties are insensitive to BH and envelope mass. The model gives red colors, a strong Balmer break, and Balmer lines broadened by electron scattering. Huge electron columns suppress the X-rays. Lifetimes are tens of Myr, and given the LRD number density, the authors argue most or all SMBHs pass through a quasi-star/LRD phase. — [arXiv:2507.09085](https://arxiv.org/abs/2507.09085)
- **Inayoshi 2025 (arXiv:2503.05537, "LRDs as the very first activity of BH growth") [V-abs].** LRD abundance peaks at z~6–8 and falls sharply at z<4, following a log-normal. The first one or two AGN episodes of a newly formed seed appear as LRDs. Dense gas enables super-Eddington bursts that make the BHs overmassive, and AGN abundance at 0<z<5 scales as ∝(1+z)^−5/2. — [arXiv:2503.05537](https://arxiv.org/abs/2503.05537)
- **Inayoshi & Maiolino 2025 (arXiv:2409.07805) [V-abs].** Balmer absorption blueshifted by a few hundred km/s implies dense nuclear outflows at super-Eddington rates. — [arXiv:2409.07805](https://arxiv.org/abs/2409.07805)
- **Rusakov et al. 2025 (arXiv:2503.16595) [V-abs].** A dense ionized cocoon, near-Eddington accretion, and "very mild neutral outflows." — [arXiv:2503.16595](https://arxiv.org/abs/2503.16595)
- **Setton et al. 2025 (arXiv:2503.02059, ApJL) [V-snip].** In the two brightest LRDs (z=3.1 and 4.47), MIRI shows a flat rest-IR slope, which rules out hot dust (T≳500 K). FIR/ALMA non-detections rule out cold dust (T≲75 K), with log L_IR/L☉ ≲ 12.2 (3σ). The authors favor an intrinsically red SED over a heavily reddened blue one. Contested by Pozzi & Zamorani 2025 (arXiv:2509.07100, "AGN-heated dust revealed in LRDs", [V-snip], argument not read). — [arXiv:2503.02059](https://arxiv.org/abs/2503.02059); [arXiv:2509.07100](https://arxiv.org/html/2509.07100v1)
- **Maiolino et al. 2024 (arXiv:2405.00504) [V-abs].** JWST AGN "lack prominent, fast outflows," which suggests dense gas lingers in the nucleus with large covering factors. The title itself calls them "feedback-free." — [arXiv:2405.00504](https://arxiv.org/abs/2405.00504)
- **King 2024b (arXiv:2410.16970) [V-abs].** Super-Eddington supply of 50–100× Eddington produces collimated emission and "no easily detectable sign of outflows." — [arXiv:2410.16970](https://arxiv.org/abs/2410.16970)
- **Lin et al. 2024 (arXiv:2412.08396) [V-abs].** 7 V-shaped broad-line green peas are local LRD analogs. 16 of 19 broad-line green peas host BHs overmassive relative to local M_BH–M★, the first such sample at z<0.4. These analogs are sub-Eddington. — [arXiv:2412.08396](https://arxiv.org/abs/2412.08396)

### Inferences (for the SWIFT confined-feedback LRD phase)
- Papers that most directly support confined or inefficient feedback in an LRD phase:
  - Kido+2025: outflow gravitationally confined, feedback regulated, about 1 M☉/yr infall.
  - Maiolino+2024: "feedback-free," no fast outflows.
  - Rusakov+2025: very mild outflows.
  - King 2024b: no detectable outflows.
  - Begelman & Dexter 2025: an envelope-bound quasi-star phase lasting tens of Myr.
  - Inayoshi 2025: first 1–2 episodes per seed are super-Eddington bursts in dense gas.
- Inayoshi & Maiolino 2025 report dense outflows (blueshifted absorption), and Wang+2024 measure an ionized outflow of about 1% L_AGN. Outflows therefore exist, but they appear to carry little energy and stay on nuclear scales.
- Possible simulation parameterization, an inference not taken from any one paper: during the LRD phase, f_Edd ≳ 1 with feedback coupling suppressed or deposited within the nucleus. The phase ends after about 10^7 yr (Begelman & Dexter) or after 1–2 episodes per BH (Inayoshi 2025).

### Gaps
- No verified "Liu/Begelman" paper separate from Begelman & Dexter 2025 was found.
- No verified Kokubo & Harikane BH* paper was found. Their 2024 paper (section 6) is a challenge to the AGN interpretation.
- No paper found quantifies the fraction of accretion power that escapes as kinetic feedback in the BH* phase.

## 5. X-ray weakness and what it implies for Eddington ratios

### Takeaway
LRDs and JWST broad-line AGN are 1–2 dex X-ray-underluminous relative to standard AGN SEDs. Two explanations dominate:
- Compton-thick, dust-poor gas, i.e. BLR clouds or an envelope (Maiolino+2024; Ji+2025).
- Intrinsically soft or weak X-ray SEDs from super-Eddington accretion, with photon index Γ≈3–4 (Pacucci & Narayan 2024; Madau & Haardt 2024; Lambrides+2024; Trinca+2026).

The super-Eddington readings favor lower masses at f_Edd > 1.

### Cited Findings
- **Yue et al. 2024 (arXiv:2404.13290) [V-abs].** Chandra stack of 34 LRDs: tentative detections at 2.9σ (soft), 3.2σ (hard) and 4.1σ (combined). The 3σ upper limits are about 1 dex (soft) and about 0.3 dex (hard) below the L_X–L_Hα relation of type-1 AGN. Absorption alone struggles to explain this, so LRDs may be intrinsically X-ray weak and empirical mass relations should be used with caution. — [arXiv:2404.13290](https://arxiv.org/abs/2404.13290)
- **Ananna et al. 2024 (arXiv:2404.19010) [V-abs].** Abell 2744 LRDs (stacked lensed exposure about 87 Ms):
  - Individual upper limits give M_BH ≲ (1.5–16)×10^6 M☉ if accretion is Eddington-limited.
  - The broad-line stack is a 2.6σ hint, corresponding to about 3.2×10^6 M☉, at least 1.5 dex below the virial masses.
  - Implication: either LRDs do not host overmassive BHs, or they accrete at a few percent of Eddington.
  — [arXiv:2404.19010](https://arxiv.org/abs/2404.19010)
- **Maiolino et al. 2024 (arXiv:2405.00504) [V-abs].** 71 JWST AGN at 2<z<11 in GOODS, almost all X-ray undetected, with upper limits 1–2 dex below standard SEDs. The authors explain this by Compton-thick, dust-poor BLR-like clouds with large covering factor. Many objects are NLSy1-like (high accretion, steep X-ray spectra). — [arXiv:2405.00504](https://arxiv.org/abs/2405.00504)
- **Lambrides et al. 2024 (arXiv:2409.13047) [V-abs].** No X-ray emission and no high-ionization lines in broad-Hα AGN. Accretion at or above Eddington reproduces the weak X-ray and UV emission and the high Balmer decrements without heavy dust, and "reduces the need for efficient production of heavy SMBH seeds." — [arXiv:2409.13047](https://arxiv.org/abs/2409.13047)
- **Pacucci & Narayan 2024 (arXiv:2407.15915) [V-abs].**
  - Setup: GRRMHD runs of M•=10^7 M☉ at z~6.
  - The X-ray weakest case is 1.4<f_Edd<4, spin 0, viewed >30° from the pole.
  - 2–10 keV bolometric corrections reach about 10^4. Photon index has median Γ=3.1 and mode 4.4.
  - A ~1.5% chance of a near-pole view matches the LRD X-ray detection rate.
  - Mass overestimate needed: a factor of about 3, which accounts for 50% of LRDs.
  — [arXiv:2407.15915](https://arxiv.org/abs/2407.15915)
- **Madau & Haardt 2024 (arXiv:2410.00417) [V-abs].** In super-Eddington funnels the corona cools to 30–40 keV, giving Γ=2.8–4.0, so most such sources are undetectable by Chandra. — [arXiv:2410.00417](https://arxiv.org/abs/2410.00417)
- **Trinca et al. 2026 (arXiv:2602.22305) [V-abs]:** see section 2. Low mass with f_Edd ≫ 1 is preferred, and bolometric corrections are extreme. — [arXiv:2602.22305](https://arxiv.org/abs/2602.22305)
- **Kokubo & Harikane 2024 (arXiv:2407.04777) [V-abs].** No NIRCam variability across rest-frame 1500–9000 Å in 3 LRDs and 2 non-LRDs, which together with X-ray faintness challenges standard AGN. The options are Compton-thick broad-line AGN with a non-variable disc, a host-dominated continuum, or scattering-dominated emission, or else a non-AGN origin (dense outflows from star formation, or Raman scattering). — [arXiv:2407.04777](https://arxiv.org/abs/2407.04777)
- **Begelman & Dexter 2025 [V-abs]:** huge electron columns suppress the X-rays. **Ji+2025 local LRD [V-abs]:** N_H > 10^24 cm^−2 is possible.

### Inferences
- The X-ray data rule out "standard thin disc plus corona at high M_BH and sub-Eddington." The surviving options either lower M_BH by about 0.5–1.5 dex at f_Edd ≳ 1, or keep M_BH and invoke Compton-thick envelopes. Both are compatible with a super-Eddington LRD phase with low radiative coupling to the ISM.

### Gaps
- Sacchi & Bogdán and other 2025 X-ray stacking papers were not verified within the budget.

## 6. Theory papers: no tension, or alternative explanations

### Takeaway
Theory offers three resolutions:
- Reduce the tension with bias and mass corrections (Li+2024; Lupi+2024; Trinca+2026).
- Explain overmassive BHs via super-Eddington or spin-driven growth in dense gas (Inayoshi & Ichikawa 2024; Inayoshi 2025; King 2024b; Begelman & Dexter 2025).
- Drop the AGN entirely in favor of supermassive stars or compact stellar systems (Nandal & Loeb 2025; Zwick+2025; Baggen+2024; Pérez-González+2024).

### Cited Findings
- **Inayoshi & Ichikawa 2024 (arXiv:2402.14706, "Birth of Rapidly Spinning, Overmassive Black Holes") [V-abs].** Matching the accreted BH mass density from the LRD luminosity function to the BH mass density at z≈4–5 requires the radiative efficiency to be doubled from 10% (significance >3σ). That implies spins about 96% of maximal from coherent, prolonged accretion. The paper also predicts jets. — [arXiv:2402.14706](https://arxiv.org/abs/2402.14706)
- **This conflicts with super-Eddington, low-efficiency models.** Pacucci & Narayan (2024) prefer spin 0. Madau & Haardt and Lambrides+ invoke super-Eddington accretion with low effective radiative output. — [arXiv:2407.15915](https://arxiv.org/abs/2407.15915); [arXiv:2410.00417](https://arxiv.org/abs/2410.00417)
- **Nandal & Loeb 2025 (arXiv:2507.12618, "Supermassive Stars Match the Spectral Signatures of JWST's LRDs", ApJ 998, 124 (2026)) [V-snip].** A GENEC Pop III supermassive star of 10^6 M☉ reproduces LRD spectra, tested on MoM-BH*-1 and The Cliff. Follow-up: arXiv:2604.19988 (pulsational mass loss builds the dense shells) [V-snip]. Caveat from press coverage: the model cannot explain all LRDs, and any detected variability would rule it out. — [arXiv:2507.12618](https://arxiv.org/abs/2507.12618); [arXiv:2604.19988](https://arxiv.org/html/2604.19988v1)
- **Zwick, Tiede & Mayer 2025 (arXiv:2507.22014) [V-snip].** Self-gravitating discs around supermassive stars, linking LRDs to direct-collapse BH progenitors. — [arXiv:2507.22014](https://arxiv.org/abs/2507.22014)
- **Chisholm et al. 2026 (arXiv:2602.15935) [V-snip].** LRDs as short-lived supermassive stars (>10^4 M☉) forming in globular clusters. — [arXiv:2602.15935](https://arxiv.org/pdf/2602.15935)
- **Baggen+2024 and Pérez-González+2024 (section 3):** stellar or compact-galaxy alternatives.
- **Volonteri+2023 and Li+2024 (section 1):** selection-based arguments for no tension.
- **Lupi+2024 and Trinca+2026 (sections 2 and 5):** mass-correction arguments for no tension.

### Inferences
- A "no tension" position needs both lower virial masses (about 0.5–1 dex) and a Lauer-bias or scatter correction. Neither alone is accepted by the Jones+2025 or Juodžbalis+2025 camps.
- For a simulation, the more robust framing is "short (~10–100 Myr), super-Eddington, feedback-confined growth episodes produce a broad scatter of M_BH/M★." That framing is supported by the scatter-evolution results (Ziparo+2026: σ ≈ 0.63 dex) and by the envelope models.

### Gaps
- **Pacucci & Loeb (mass-estimate paper):** no specific paper was verified.
- **Natarajan et al. (UHZ1 heavy seed, believed to be arXiv:2308.02654):** not verified because of API rate limiting.
- **Dark-star (Freese et al.) LRD papers:** not verified.
- **"Zhang+" selection-bias paper:** not found.
- **arXiv:2412.14248:** appeared in search results but its content was not checked. It may be a Lauer-bias or super-Eddington mass paper, so it needs checking before citing.
