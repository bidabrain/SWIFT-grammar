#!/usr/bin/env python3
"""Figure: why a density-dependent Booth & Schaye (2009) boost does nothing
at our resolution, compared with a uniform multiplier.

Boost as implemented in SPIN_JET (black_holes.h):
    boost = alpha * (n_H / n_H*)**beta   if n_H > n_H*
          = alpha                        otherwise
with n_H the kernel-averaged hydrogen density at the BH (GasDensities).

Post-processes a NO-boost baseline run (UnsuppressedEddingtonFractions are
then the bare Krumholz ratios) and applies the boost a posteriori:
  (a) boost factor vs n_H for several beta (alpha=1),
  (b) distribution of n_H at the BHs (pooled over a redshift window),
  (c) fraction of BHs whose boosted raw Eddington ratio exceeds the LRD gate
      threshold, vs z, for density-dependent boosts and a uniform x alpha.

Usage
-----
    python3 plot_boost_beta_ineffective.py /gpfs/dbi224/LRD/LRD_base_free \
        --out /gpfs/dbi224/LRD/boost_beta_ineffective.png
"""

import argparse
import glob
import os
import re
import sys
import textwrap

import numpy as np

try:
    import h5py
except ImportError:
    sys.exit("This script needs h5py.")

M_P = 1.67262192369e-24
X_H = 0.752
KEY = "Conversion factor to physical CGS (including cosmological corrections)"

C_BETA = {1.0: "#2a78d6", 2.0: "#eb6834", 3.0: "#1baf7a"}
C_UNIFORM = "#4a3aa8"
INK, INK2, GRID = "#2b2b28", "#55554f", "#e4e3df"


def boost(n_h, alpha, beta, n_star):
    return np.where(n_h > n_star, alpha * (n_h / n_star) ** beta, alpha)


def read(path):
    with h5py.File(path, "r") as f:
        z = float(np.atleast_1d(f["Header"].attrs["Redshift"])[0])
        if int(np.atleast_1d(f["Header"].attrs["NumPart_Total"])[5]) == 0:
            return z, None, None
        b = f["PartType5"]
        d = b["GasDensities"]
        n_h = np.asarray(d[:], float) * float(np.atleast_1d(d.attrs[KEY])[0]) * X_H / M_P
        e = np.asarray(b["UnsuppressedEddingtonFractions"][:], float)
    return z, n_h, e


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run", help="no-boost baseline run directory")
    ap.add_argument("--out", default="boost_beta_ineffective.png")
    ap.add_argument("--betas", default="1,2,3")
    ap.add_argument("--n-star", type=float, default=0.1, help="n_H* [cm^-3]")
    ap.add_argument("--uniform-alpha", type=float, default=30.0)
    ap.add_argument("--gate", type=float, default=1.0, help="LRD gate threshold")
    ap.add_argument("--pool-zmin", type=float, default=4.0)
    ap.add_argument("--pool-zmax", type=float, default=10.0)
    ap.add_argument("--zmin", type=float, default=1.0)
    args = ap.parse_args(argv)
    betas = [float(b) for b in args.betas.split(",")]

    snaps = sorted(p for p in glob.glob(os.path.join(args.run, "snap_*.hdf5"))
                   if re.search(r"snap_\d+\.hdf5$", p))
    zs, frac_beta, frac_uni, pooled = [], {b: [] for b in betas}, [], []
    for p in snaps:
        z, n_h, e = read(p)
        if n_h is None or z < args.zmin or n_h.size < 20:
            continue
        zs.append(z)
        for b in betas:
            frac_beta[b].append(np.mean(e * boost(n_h, 1.0, b, args.n_star) > args.gate))
        frac_uni.append(np.mean(e * args.uniform_alpha > args.gate))
        if args.pool_zmin <= z <= args.pool_zmax:
            pooled.append(n_h)
    zs = np.array(zs)
    pooled = np.concatenate(pooled)
    f_above = np.mean(pooled > args.n_star)
    print(f"{len(zs)} snapshots; pooled {pooled.size} BH-snapshots at "
          f"{args.pool_zmin}<=z<={args.pool_zmax}; fraction n_H>n_H*: {f_above:.4f}")

    def epoch_mean(arr, lo, hi):
        arr = np.asarray(arr)
        m = (zs >= lo) & (zs <= hi)
        return 100 * arr[m].mean() if m.any() else np.nan

    hi_lo, hi_hi = args.pool_zmin, args.pool_zmax
    uni_hi = epoch_mean(frac_uni, hi_lo, hi_hi)
    beta_hi = {b: epoch_mean(frac_beta[b], hi_lo, hi_hi) for b in betas}
    beta_lo = {b: epoch_mean(frac_beta[b], args.zmin, 3.0) for b in betas}
    uni_lo = epoch_mean(frac_uni, args.zmin, 3.0)
    print(f"mean % crossing at {hi_lo}<=z<={hi_hi}: uniform {uni_hi:.3f}, "
          + ", ".join(f"beta={b:g} {beta_hi[b]:.3f}" for b in betas))
    print(f"mean % crossing at {args.zmin}<=z<=3: uniform {uni_lo:.3f}, "
          + ", ".join(f"beta={b:g} {beta_lo[b]:.3f}" for b in betas))

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.size": 9.5, "axes.edgecolor": "#8a8a85",
                         "axes.linewidth": 0.8, "xtick.color": INK2,
                         "ytick.color": INK2, "axes.labelcolor": INK, "text.color": INK})
    fig = plt.figure(figsize=(12, 8.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1], width_ratios=[1, 1.15],
                          left=0.07, right=0.98, top=0.95, bottom=0.33,
                          hspace=0.22, wspace=0.22)
    ax_b = fig.add_subplot(gs[0, 0])
    ax_h = fig.add_subplot(gs[1, 0], sharex=ax_b)
    ax_f = fig.add_subplot(gs[:, 1])

    def tidy(ax):
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.grid(True, color=GRID, lw=0.6)
        ax.set_axisbelow(True)

    # (a) boost factor vs n_H
    n = np.logspace(-5, 1, 400)
    for b in betas:
        ax_b.plot(n, boost(n, 1.0, b, args.n_star), color=C_BETA.get(b, INK2), lw=2,
                  label=fr"density-dependent, $\beta={b:g}$")
    ax_b.plot(n, np.full_like(n, args.uniform_alpha), color=C_UNIFORM, lw=2,
              label=fr"uniform $\times{args.uniform_alpha:g}$")
    ax_b.axvline(args.n_star, color=INK2, lw=1, ls="--")
    ax_b.text(args.n_star / 1.2, 2.0, fr"$n_{{\rm H}}^* = {args.n_star:g}$ cm$^{{-3}}$",
              color=INK2, fontsize=8.5, ha="right")
    ax_b.set_xscale("log"); ax_b.set_yscale("log")
    ax_b.set_ylim(0.6, 1e4)
    ax_b.set_ylabel("boost factor")
    ax_b.set_title("(a) boost factor applied to the Krumholz rate", loc="left", fontsize=9.5)
    ax_b.legend(fontsize=8, frameon=False, loc="upper left")
    plt.setp(ax_b.get_xticklabels(), visible=False)
    tidy(ax_b)

    # (b) n_H distribution at BHs
    bins = np.logspace(-5, 1, 49)
    ax_h.hist(pooled, bins=bins, color="#8a8a85", edgecolor="white", linewidth=0.6)
    ax_h.axvline(args.n_star, color=INK2, lw=1, ls="--")
    ax_h.axvspan(args.n_star, 10, color=C_BETA[2.0], alpha=0.08, lw=0)
    ax_h.text(0.98, 0.92, f"{100 * f_above:.2f}% of BHs\nabove $n_{{\\rm H}}^*$",
              transform=ax_h.transAxes, ha="right", va="top", fontsize=9)
    ax_h.set_xscale("log")
    ax_h.set_xlabel(r"$n_{\rm H}$ at the BH (kernel-averaged) [cm$^{-3}$]")
    ax_h.set_ylabel("number of BHs")
    ax_h.set_title(fr"(b) gas density at the BHs, pooled ${args.pool_zmin:g} \leq z \leq "
                   fr"{args.pool_zmax:g}$", loc="left", fontsize=9.5)
    tidy(ax_h)

    # (c) fraction crossing the gate vs z
    order = np.argsort(zs)[::-1]
    x = 1 + zs[order]
    ax_f.plot(x, 100 * np.array(frac_uni)[order], color=C_UNIFORM, lw=2,
              label=fr"uniform $\times{args.uniform_alpha:g}$")
    for b in betas:
        ax_f.plot(x, 100 * np.array(frac_beta[b])[order], color=C_BETA.get(b, INK2),
                  lw=2, label=fr"density-dependent, $\beta={b:g}$")
    ax_f.set_xscale("log")
    ticks = [z for z in (1, 2, 3, 5, 7, 10, 14) if args.zmin <= z <= zs.max() + 0.5]
    ax_f.set_xticks([1 + t for t in ticks])
    ax_f.set_xticks([], minor=True)
    ax_f.set_xticklabels([str(t) for t in ticks])
    ax_f.set_xlim(x.max() * 1.03, x.min() / 1.03)
    ax_f.set_ylim(bottom=0)
    ax_f.set_xlabel("redshift z")
    ax_f.set_ylabel(fr"BHs with boosted $f_{{\rm Edd,raw}} > {args.gate:g}$ [%]")
    ax_f.set_title(fr"(c) fraction of BHs that would cross the LRD gate ($f_{{\rm Edd,raw}}>{args.gate:g}$)",
                   loc="left", fontsize=9.5)
    ax_f.legend(fontsize=8.5, frameon=False, loc="upper right")
    tidy(ax_f)

    caption = (
        "Figure: A density-dependent boost cannot ignite the LRD phase at our resolution; a uniform "
        "multiplier can. Post-processing of the no-boost baseline run "
        f"{os.path.basename(os.path.normpath(args.run))} (Krumholz accretion, gas particle mass "
        "~9e6 Msun): the recorded raw Eddington ratios are multiplied a posteriori by the boost "
        "factor as implemented in SPIN_JET, boost = alpha (n_H/n_H*)^beta for n_H > n_H* and alpha "
        f"otherwise (alpha = 1, n_H* = {args.n_star:g} cm^-3). "
        "(a) The density-dependent boost only acts to the right of n_H*; the uniform boost acts "
        "everywhere. (b) The kernel-averaged hydrogen density at the BHs, which averages over ~50 gas "
        "neighbours on kpc scales, is 1e-4 to 1e-2 cm^-3: only "
        f"{100 * f_above:.2f}% of BHs at {args.pool_zmin:g} <= z <= {args.pool_zmax:g} lie above "
        "n_H*, so for almost every BH the density-dependent boost equals 1 regardless of beta. "
        f"(c) Consequently, in the LRD epoch ({hi_lo:g} <= z <= {hi_hi:g}) raising beta from "
        f"{betas[0]:g} to {betas[-1]:g} keeps the fraction of BHs crossing the LRD gate "
        f"(f_Edd,raw > {args.gate:g}) at "
        + "/".join(f"{beta_hi[b]:.3f}" for b in betas)
        + f"% (beta = " + "/".join(f"{b:g}" for b in betas) + "), "
        f"whereas a uniform x{args.uniform_alpha:g} boost gives {uni_hi:.2f}%. The density-dependent "
        f"boost only becomes active at z < 3 (mean {beta_lo[betas[-1]]:.2f}% for beta = {betas[-1]:g} "
        f"at {args.zmin:g} <= z <= 3), when the gas around BHs becomes denser, i.e. after the epoch "
        "in which LRDs are observed. Increasing beta therefore cannot place the ignition at the right "
        "time; only n_H* (a resolution-dependent choice) or a uniform alpha can. "
        "This is a static forecast that ignores the response of the gas to changed feedback."
    )
    fig.text(0.07, 0.25, "\n".join(textwrap.wrap(caption, 150)), ha="left", va="top",
             fontsize=9, color=INK, linespacing=1.45)

    fig.savefig(args.out, dpi=160)
    with open(os.path.splitext(args.out)[0] + "_caption.txt", "w") as fh:
        fh.write(caption + "\n")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
