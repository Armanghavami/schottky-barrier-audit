"""Figures of version 13 (short version Figs. 1-2): python3 fig_v13.py database/audit_db_v4.json figures
Needs a LaTeX installation with mathptmx and cm-super (text.usetex)."""
import json, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
DB, OUT = sys.argv[1], sys.argv[2]
rows = [r for r in json.load(open(DB)) if r.get("verdict") not in (None, "not tested")]
plt.rcParams.update({"text.usetex": True, "text.latex.preamble": r"\usepackage{mathptmx}", "font.family": "serif", "font.size": 8, "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5, "xtick.direction": "in", "ytick.direction": "in", "pdf.fonttype": 42})
ARR, FIT, DIO, DOP = "#C0392B", "#1F5FA8", "#1E8449", "#7D3C98"
def rng(v): return (v[0], v[1]) if isinstance(v, (list, tuple)) else (v, v)
def cls(r):
    w = r.get("wall_class", "gated")
    if w == "diode": return "dio"
    if w == "doped": return "dop"
    return "arr" if r["method"] in ("AK", "AX") else "fit"
STY = {"arr": dict(marker="o", ms=4.0, mfc=ARR, mec="white", mew=0.4, c=ARR),
       "fit": dict(marker="s", ms=3.6, mfc="white", mec=FIT, mew=0.8, c=FIT),
       "dio": dict(marker="^", ms=4.4, mfc=DIO, mec="white", mew=0.4, c=DIO),
       "dop": dict(marker="D", ms=3.8, mfc=DOP, mec="white", mew=0.4, c=DOP)}
N = {k: sum(cls(r) == k for r in rows) for k in STY}
LAB = {"arr": f"Gated, activation energy at the kink ({N['arr']})", "fit": f"Gated, fit including tunneling ({N['fit']})",
       "dio": f"Ungated diode, thick depletion wall ({N['dio']})", "dop": f"Ungated, wall thinned by doping ({N['dop']})"}

# ---------- Fig. 1 ----------
fig, ax = plt.subplots(figsize=(3.5, 3.35))
lo, hi = 0.0, 1.8
ax.fill_between([lo, hi], [lo-.2, hi-.2], [lo+.2, hi+.2], color="k", alpha=.05, lw=0)
ax.fill_between([lo, hi], [lo-.1, hi-.1], [lo+.1, hi+.1], color="k", alpha=.10, lw=0)
ax.plot([lo, hi], [lo, hi], color="#333", lw=.8)
ax.plot([lo, hi], [lo/2, hi/2], color="#777", lw=.6, ls=(0, (3, 2)))
ax.text(1.78, .80, r"$\phi_\mathrm{n}+\phi_\mathrm{p}=E_\mathrm{g}/2$", color="#555", fontsize=7, ha="right", va="top")
ax.text(1.36, 1.28, r"$\phi_\mathrm{n}+\phi_\mathrm{p}=E_\mathrm{g}$", color="#333", fontsize=7, ha="left", va="top", rotation=0)
for order in ("dio", "dop", "fit", "arr"):
    for r in rows:
        k = cls(r)
        if k != order: continue
        g0, g1 = rng(r["gap"]); n0, n1 = rng(r["phi_n"]); p0, p1 = rng(r["phi_p"])
        x = .5*(g0+g1); s = r["sum"]; s0, s1 = n0+p0, n1+p1
        st = STY[k]
        ax.errorbar(x, s, xerr=[[x-g0], [g1-x]], yerr=[[max(s-s0, 0)], [max(s1-s, 0)]], fmt="none", ecolor=st["c"], elinewidth=.5, alpha=.5, zorder=2)
        ax.plot(x, s, ls="none", marker=st["marker"], ms=st["ms"], mfc=st["mfc"], mec=st["mec"], mew=st["mew"], zorder=3 if k != "arr" else 4)
h = [Line2D([], [], ls="none", marker=STY[k]["marker"], ms=STY[k]["ms"], mfc=STY[k]["mfc"], mec=STY[k]["mec"] if k == "fit" else STY[k]["c"], mew=STY[k]["mew"] if k == "fit" else .4) for k in ("dio", "fit", "dop", "arr")]
l = [LAB[k] for k in ("dio", "fit", "dop", "arr")]
h += [Patch(color="k", alpha=.15, lw=0), Patch(color="k", alpha=.05, lw=0)]
l += [r"Pass ($\pm$0.1 eV)", r"Borderline ($\pm$0.2 eV)"]
ax.legend(h, l, loc="upper left", frameon=False, fontsize=6.3, handletextpad=.3, borderaxespad=.2, labelspacing=.35)
ax.set_xlim(lo, hi); ax.set_ylim(-.03, hi); ax.set_aspect("equal")
ax.set_xlabel(r"Band gap of the semiconductor, $E_\mathrm{g}$ (eV)")
ax.set_ylabel(r"Reported barrier sum, $\phi_\mathrm{n}+\phi_\mathrm{p}$ (eV)")
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
fig.tight_layout(pad=.25); fig.savefig(OUT + "/fig1_audit.pdf"); fig.savefig(OUT + "/fig1_audit.png", dpi=400); plt.close(fig)

# ---------- Fig. 2 ----------
fig, (a, b) = plt.subplots(1, 2, figsize=(7.16, 2.45), gridspec_kw=dict(width_ratios=[1.15, 1], wspace=.32))
order = ["dio", "fit", "dop", "arr"]
names = ["Ungated diodes,\nthick wall", "Gated, fit with\ntunneling", "Ungated, wall\nthinned by doping", "Gated, activation\nenergy at kink"]
rngd = np.random.default_rng(3)
for yi, k in enumerate(order):
    ds = np.array([r["delta"] for r in rows if cls(r) == k])
    yy = yi + rngd.uniform(-.17, .17, len(ds))
    st = STY[k]
    a.plot(ds, yy, ls="none", marker=st["marker"], ms=st["ms"], mfc=st["mfc"], mec=st["mec"], mew=st["mew"], zorder=3)
    med = np.median(ds)
    a.plot([med, med], [yi-.3, yi+.3], color=st["c"], lw=1.2, zorder=4)
    nf = int(np.sum(ds < -.2)); no = int(np.sum(ds > .2))
    a.text(.58, yi, f"{len(ds)} pairs\n{nf} short, {no} over", fontsize=6.2, va="center", ha="left", color="#333")
a.axvspan(-.2, .2, color="k", alpha=.05, lw=0); a.axvspan(-.1, .1, color="k", alpha=.10, lw=0)
a.axvline(0, color="#333", lw=.7)
a.set_yticks(range(4)); a.set_yticklabels(names, fontsize=6.8); a.set_ylim(-.6, 3.6); a.set_xlim(-1.05, 1.0)
a.set_xlabel(r"Shortfall, $\phi_\mathrm{n}+\phi_\mathrm{p}-E_\mathrm{g}$ (eV)")
a.text(-.02, 1.04, r"\textbf{(a)}", transform=a.transAxes, fontsize=9, va="bottom", ha="right")
for sp in ("top", "right"): a.spines[sp].set_visible(False)
# (b) by year, gated pairs
for k in ("fit", "arr"):
    pts = [(r["year"], r["delta"]) for r in rows if cls(r) == k and r.get("year")]
    st = STY[k]
    xs = np.array([p[0] for p in pts], float) + (-.18 if k == "fit" else .18) + rngd.uniform(-.1, .1, len(pts))
    b.plot(xs, [p[1] for p in pts], ls="none", marker=st["marker"], ms=st["ms"], mfc=st["mfc"], mec=st["mec"], mew=st["mew"], zorder=3, label=LAB[k].split(" (")[0])
b.axhspan(-.2, .2, color="k", alpha=.05, lw=0); b.axhspan(-.1, .1, color="k", alpha=.10, lw=0); b.axhline(0, color="#333", lw=.7)
b.set_xlim(2014.3, 2025.7); b.set_ylim(-1.05, .55); b.set_xticks(range(2015, 2026, 2))
b.set_xlabel("Year the device was published"); b.set_ylabel(r"Shortfall (eV)")
b.legend(loc="upper right", frameon=False, fontsize=6.3, handletextpad=.3)
b.text(-.02, 1.04, r"\textbf{(b)}", transform=b.transAxes, fontsize=9, va="bottom", ha="right")
for sp in ("top", "right"): b.spines[sp].set_visible(False)
fig.subplots_adjust(left=.115, right=.985, bottom=.19, top=.91)
fig.savefig(OUT + "/fig2_classes.pdf"); fig.savefig(OUT + "/fig2_classes.png", dpi=400)
print(N)
