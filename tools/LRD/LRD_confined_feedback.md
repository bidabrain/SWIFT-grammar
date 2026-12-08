# LRD confined-feedback phase — implementation notes & progress

**Branch:** `LRD`  ·  **Subgrid model:** `SPIN_JET` (`src/black_holes/SPIN_JET/`)
**Last updated:** 2026-09-07

## 1. Motivation (one paragraph)

The envelope / "black-hole star" picture of Little Red Dots (Kido et al. 2025;
Naidu et al. 2025) implies that during the LRD phase AGN feedback is not merely
weak but *gravitationally confined* and re-radiated as soft (~6000 K)
photospheric emission that does not couple to galaxy-scale gas. We test whether
a single mechanism — **feedback confinement during a super-Eddington phase** —
lets a hydro simulation realise the rapid-growth phase (helping massive BHs
reach the JWST-inferred masses at z > 6) while changing when/how AGN energy
reaches the CGM. Accretion physics is left untouched: we reuse SWIFT's
three-mode disc model (Husko et al.); its slim-disc branch already treats
super-Eddington radiative efficiency reasonably. The only addition is a
**delay/gate in front of the standard AGN feedback**.

## 2. Design decision (what we actually implemented)

Following D. Schleicher's reply, we adopt the **single-parameter
accretion-rate criterion** as the primary trigger (the column-density route is
kept only as a post-processing robustness check, see §6):

- **Trigger (entry/exit):** the BH is in the LRD confined phase whenever the
  **raw, unsuppressed Bondi-based Eddington ratio** exceeds a critical value
  `f_LRD`. "Unsuppressed" = *before* the `max_eddington_fraction` cap and
  *before* accretion-efficiency suppression — so the criterion is decoupled
  from the Eddington cap (this is the "use option 1" choice we agreed on). The
  flag is recomputed every active step, so exit is automatic when `mdot` drops.
- **Gate (what is confined):** while flagged, the AGN feedback energy is **not
  added to the coupling reservoirs** (`energy_reservoir`, `jet_reservoir`).
  I.e. the confined energy is neither stored nor injected — it is assumed
  radiated away softly and lost to CGM coupling. Accretion and BH growth
  continue normally, so the BH grows without self-regulation.

The trigger uses `mdot`; the thing gated is *feedback coupling*. Accretion is
never modified.

## 3. Code changes

All in `src/black_holes/SPIN_JET/`.

### New parameters (`black_holes_properties.h`)
- `int use_lrd_confinement` — master switch (default **0/off**, so existing
  runs are byte-for-byte unaffected).
- `float lrd_eddington_fraction` — the critical unsuppressed Eddington ratio
  `f_LRD`. Required (and must be > 0) when the switch is on; set to a large
  sentinel otherwise.
- Parsed from YAML keys:
  - `SPINJETAGN:use_lrd_confinement` (optional int, default 0)
  - `SPINJETAGN:lrd_confinement_eddington_fraction` (float, required if on)

### New per-BH fields (`black_holes_part.h`)
- `float eddington_fraction_unsuppressed` — the raw Bondi Eddington ratio (the
  decision variable), stored for output.
- `char in_lrd_phase` — 1 while confined, 0 otherwise (recomputed each step).
- `float lrd_confined_mass` — cumulative subgrid mass grown while confined
  (diagnostic for the confined-growth prediction).

### Logic (`black_holes.h`, `black_holes_prepare_feedback`-side accretion routine)
- Capture the unsuppressed ratio right before the Eddington cap:
  `eddington_fraction_unsuppressed = accr_rate / Eddington_rate` (pre-cap,
  pre-efficiency) and store it on the bpart.
- After efficiencies are set, set `in_lrd_phase = use_lrd_confinement &&
  (eddington_fraction_unsuppressed > lrd_eddington_fraction)`.
- Gate reservoir accumulation: the `jet_reservoir` / `energy_reservoir`
  increments are wrapped in `if (!bp->in_lrd_phase) { ... }`.
- Track confined growth: `if (in_lrd_phase) lrd_confined_mass += delta_m_real`.
- Initialise the three new fields in `black_holes_first_init_bpart` (ICs) and
  `black_holes_create_from_gas` (runtime seeding); sum `lrd_confined_mass` in
  `black_holes_swallow_bpart` (mergers). `in_lrd_phase` is not merged (it is
  recomputed each step).

### New snapshot output fields (`black_holes_io.h`, `num_fields` 63 → 66)
- `UnsuppressedEddingtonFractions` — raw Bondi `mdot / mdot_Edd`.
- `LRDConfinedFlags` — 0/1 current confinement state.
- `LRDConfinedMasses` — cumulative mass grown while confined.

### Example parameter file
- `examples/parameter_example.yml` (SPINJETAGN block) documents the two new
  keys with `use_lrd_confinement: 0` and
  `lrd_confinement_eddington_fraction: 100.`.

## 4. Important caveat: which Eddington ratio, and the cap

- SWIFT's standard `EddingtonFractions` output is the **post-cap** value. With
  `max_eddington_fraction = 1` its super-Eddington tail is clipped and useless
  for choosing `f_LRD`. **Use `UnsuppressedEddingtonFractions`** (added here),
  or run the baseline with a large `max_eddington_fraction`.
- The internal Eddington rate uses the spin-dependent Novikov–Thorne radiative
  efficiency (4%–40%), **not** a fixed 0.1. So `f_LRD` is defined relative to
  this spin-dependent Eddington rate; the same threshold corresponds to
  different absolute `mdot` for different spins. This is intrinsic to the model
  and consistent with how `mdot_crit_ADAF` is defined. Worth stating in the
  paper.

## 5. Step C — measuring the distributions (do this first)

`tools/LRD/measure_bh_distributions.py` reads baseline snapshots and reports,
per snapshot / redshift:
- percentiles of subgrid mass, unsuppressed Eddington ratio, and a proxy
  nuclear column `N_H = X_H · rho_gas · L / m_p` (default `L = kernel_gamma·h`);
- the flagged fraction above a grid of Eddington-ratio and column thresholds;
- the **Spearman correlation between the Eddington ratio and the column** — the
  key number for deciding whether the column criterion is redundant;
- LRD-flag counts and confined-mass fractions (if those fields are present).

Run, e.g.:
```
python3 tools/LRD/measure_bh_distributions.py --plot --outdir lrd_figs snap_*.hdf5
```
Pick `f_LRD` from the high tail (e.g. p99 / knee of the PDF). If |rho| is high,
one parameter suffices (answers Schleicher's post-processing question).

## 6. Open questions / TODO

- [ ] **Choose `f_LRD` from data** (step C on a baseline box). Advisor's
  suggested starting point: ~100 × Eddington.
- [ ] **Confinement = lost vs delayed?** We currently *drop* the confined
  energy (don't accumulate the reservoir). Alternative: keep the reservoir but
  gate *injection*, releasing it after the phase — contradicts "cannot couple",
  so we chose lost. Revisit if the CGM response looks wrong.
- [ ] **Leftover reservoir at entry.** Energy accumulated *before* entering the
  LRD phase can still inject on the entry step. Negligible in practice; add an
  injection-side gate if we want strictly zero coupling during confinement.
- [ ] **Column-density criterion as robustness check.** Implement an optional
  second gate on the proxy `N_H` (Compton-thick), then compare LRD demographics
  with the mdot-only run. Needs a boost-factor-style proxy column (advisor's
  main worry — most ad hoc part).
- [ ] **Exit hysteresis?** Currently a hard threshold; consider separate
  entry/exit thresholds to avoid rapid flickering near `f_LRD`.
- [ ] Verify a full build (`./configure ... --with-subgrid=SPIN_JET_EAGLE-XL`
  then `make`); the tree here is not yet configured.

## 7. Mapping to Schleicher's reply
- "boost factor for the column is the most ad hoc part" → we made the
  accretion-rate criterion primary; column is demoted to a check.
- "critical accretion rate, e.g. 100 × Edd, one parameter" → exactly
  `lrd_confinement_eddington_fraction`.
- "tell me the range of mdot and column in your sims" → `tools/LRD/`
  measurement script (step C).
- "check via post-processing whether you need both criteria" → the Spearman
  correlation + threshold-fraction tables in the same script.

## 8. Exit mechanism (2026-12-04, branch `lrd_dev`)

Why: without an exit the gate is an absorbing state (T3 runaway, `crash_nan_subgrid_mass.md` §7).
Rule for every change below: **it only acts when `use_lrd_confinement: 1`.** With confinement off,
`in_lrd_phase` stays 0, the new block in `black_holes_prepare_feedback` is skipped, the confined-energy
branch and the LRD timestep branch are never taken, so the physics is unchanged. The new parameters are
not even read. What does change for every run: the `bpart` struct (old restart files cannot be read)
and 8 extra (zero) output fields.

`in_lrd_phase` is now a state carried between steps (before: recomputed each step).

| Step | Rule |
|---|---|
| f_ctrl | raw f_Edd (before cap); with E1: min(raw, f_gas), f_gas = (M_avail/t_ff)/Ṁ_Edd |
| entry | not in phase, f_ctrl > `lrd_confinement_eddington_fraction`, episodes < `lrd_max_number_of_episodes` (0 = ∞), M_sub < mass limit |
| exit (any) | f_ctrl < `lrd_exit_eddington_fraction` after `lrd_min_episode_duration_Myr`; episode ≥ `lrd_max_episode_duration_Myr` (E0); M_sub ≥ `lrd_max_subgrid_mass_in_seed_masses`×M_seed (E0) |
| E1 accretion | in phase: Ṁ = min(Ṁ_raw, M_avail/t_ff, cap) |
| timestep | in phase: dt_BH = `lrd_max_mass_growth_per_step`×M_sub/Ṁ (instead of dt_heat/dt_jet), still ≤ dt_ang_mom |

E1 definitions: M_avail = ngb_mass − max(0, M_sub − M_dyn) (kernel gas minus what the BH already took beyond
its dynamical mass; the nibbling floor is not used because `min_gas_mass_for_nibbling` = m_gas makes "mass above
the floor" ≈ 0); t_ff = sqrt(3π / (32 G ρ_k)), ρ_k = ngb_mass / (4π/3 (γ_K h a)³).
Order of magnitude (n_H ~ 1e-2, ngb_mass ~ 4e8 Msun): t_ff ~ 400 Myr, M_avail/t_ff ~ 1 Msun/yr, so
f_gas ~ 1e8 Msun / M_BH. Seeds grow at the cap until ~1e6, then at ~1 Msun/yr, and exit at ~1e7–1e8 Msun.

Defaults reproduce the old gate exactly (f_out = f_in, no t_min, no E0 limit, E1 off); then a warning is printed
that there is no exit.

Caveat for E0 by duration: at the cap of 100 the e-folding time is ~0.4 Myr (T3), so t_LRD = 10 or 30 Myr
means 25–75 e-folds. A duration exit alone does not prevent runaway; use it with the mass limit or with E1.

E2 (commit `7f715602c`, `lrd_energy_release: 1`): during an episode the energy that would have entered the
reservoirs (ε_f ε_r + ε_w + ε_f,jet ε_j)·Δm c² is added to one budget `lrd_episode_energy`. Exit when it exceeds
`lrd_binding_energy_efficiency` × M_sub c². On any exit, `lrd_release_fraction` × budget is added back and split
the model's own way, with the efficiencies of the exit step: thermal share (ε_f ε_r + ε_w)/(ε_f ε_r + ε_w + ε_f,jet ε_j),
rest to the jet reservoir (`lrd_release_channel: Model`); or all thermal (`Thermal`). Existing injection rules then
apply: thermal share injected in one step (burst), jet share at ≤ 2 N_jet kicks per step (gradual). Merger: a
pending budget of the swallowed BH joins the episode of the survivor if it is in the phase, else is released (E2) or lost.
Caveat: E_bind ∝ M_sub c² makes the energy exit a per-episode growth factor 1 + ε_b/ε_c (ε_c ≈ 0.15 in T4); the
kernel-scale E_bind (~1e55 erg) would end episodes after ~100 Msun. Envelope-scale E_bind: question for Dominik.

New outputs: `LRDNumberOfEpisodes`, `LRDTotalTimes`, `LRDLastEntryScaleFactors`, `LRDLastExitScaleFactors`
(−1 = never), `LRDSpinsAtEntry`, `LRDSpinsAtExit`, `LRDConfinedEnergies`, `GasLimitedEddingtonFractions`
plus `LRDEpisodeConfinedEnergies`, `LRDReleasedEnergies` (`num_fields` 66 → 76). Mergers: confined energy summed; total time and episode count = max; episode state from
the surviving BH.

Not done here on purpose (would change runs without LRD): boost scope B1/B2, double-precision M² in
`black_hole_angular_momentum_magnitude()`.

### 8.1 Check results and phase-only Eddington cap (2026-12-08)

Check runs (T3 setup, ICs → z=4): E0 (job 1666938) and E2 (1666940) stable, entries/exits work, no NaN;
E1 (1666939) crashed at z=10.17. Details and figures: science plan `#checks` and `#exitdesign`.
- E1 fails at this resolution: the kernel (γ_K h a ≈ 0.5 pkpc, ~3e8 Msun, ~10 % of the FOF gas, i.e. the whole
  central galaxy) gives M_avail/t_ff ≈ 15–30 Msun/yr, ≫ Eddington for seeds; the 100× cap binds and BHs grow to
  4–8e8 before the kernel is emptied. (The order-of-magnitude estimate above, t_ff ~ 400 Myr, was wrong for dense
  centres: t_ff ≈ 11 Myr there.) Crash: dynamical mass < 0 in the nibbling branch (`black_holes.h`
  "negative mass ... stopping"); probable cause ε_r+ε_j+ε_w ≈ 2 at high spin times a super-Eddington Ṁ on a
  4e8 BH (not verified).
- E2 with E_bind = ε_b M_sub c² is a doubling limit; not adopted. The release part (f_rel) is independent.
- Considered and dropped (no feedback in the phase is a hard requirement): kernel temperature (in-phase BHs sit at
  10^4.0–4.3 K, entropy floor; cannot be compared with a physical T_crit), subgrid reservoir f_res × M_kernel
  (= E1 with a free factor), absolute Ṁ_crit (Schleicher+2013 0.14 Msun/yr) as entry/exit on the Bondi rate (no BH
  reaches 0.03 Msun/yr in T4; Ṁ ∝ M² makes it absorbing), mass-dependent Eddington threshold (absorbing),
  partial coupling f_c (feedback on: not an LRD).

New parameter `lrd_max_eddington_fraction` (default `max_eddington_fraction`; read only with confinement on):
in the phase Ṁ = min(Ṁ_raw, [E1 limit], lrd_max_eddington_fraction·Ṁ_Edd), then the global cap. Entry/exit still
use the raw ratio. Idea: no feedback in the phase, but growth limited (Schleicher+2013: quasi-star accretion
"only limited by the Eddington rate corresponding to the total mass"), so the environment can change on the
e-folding time (~50 Myr/f) and the BH leaves via f_raw < f_out. Test runs `/gpfs/dbi224/LRD/LRD_cap{3,10,30}`:
f_in 1, f_out 0.5, E0 time/episode limits off, E1/E2 off, safety mass limit 1000 M_seed = 1e8 Msun.
