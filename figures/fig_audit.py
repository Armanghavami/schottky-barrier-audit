"""Figure 1 of the short version of the paper: barrier sum against band gap for every tested pair of the audit (audit_db_v3.json)."""
import json, sys, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "database", "audit_db_v3.json")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig1_audit")
rows = [r for r in json.load(open(DB)) if r.get("verdict") not in (None, "not tested")]

def rng(v):
    return (v[0], v[1]) if isinstance(v, (list, tuple)) else (v, v)

ARR, FIT = "#D55E00", "#0072B2"
plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans", "axes.linewidth": 0.6,
                     "xtick.major.width": 0.6, "ytick.major.width": 0.6})
fig, ax = plt.subplots(figsize=(3.4, 3.2), dpi=300)
lo, hi = 0.0, 1.75
ax.fill_between([lo, hi], [lo - 0.2, hi - 0.2], [lo + 0.2, hi + 0.2], color="#000000", alpha=0.06, lw=0)
ax.fill_between([lo, hi], [lo - 0.1, hi - 0.1], [lo + 0.1, hi + 0.1], color="#000000", alpha=0.10, lw=0)
ax.plot([lo, hi], [lo, hi], color="#444444", lw=0.8)
ax.plot([lo, hi], [lo / 2, hi / 2], color="#888888", lw=0.6, ls=(0, (3, 2)))
ax.text(1.72, 0.80, "sum = Eg/2", color="#555555", fontsize=6.5, ha="right", va="bottom")
ax.text(1.40, 1.30, "sum = Eg", color="#333333", fontsize=7, ha="left", va="top")

n = {"arr": 0, "fit": 0}
for r in rows:
    g0, g1 = rng(r["gap"]); n0, n1 = rng(r["phi_n"]); p0, p1 = rng(r["phi_p"])
    x = 0.5 * (g0 + g1); s = r["sum"]; s0, s1 = n0 + p0, n1 + p1
    arr = r["method"] in ("AK", "AX")
    c = ARR if arr else FIT
    n["arr" if arr else "fit"] += 1
    ax.errorbar(x, s, xerr=[[x - g0], [g1 - x]], yerr=[[max(s - s0, 0)], [max(s1 - s, 0)]],
                fmt="none", ecolor=c, elinewidth=0.5, alpha=0.55, zorder=2)
    if arr:
        ax.plot(x, s, "o", ms=4.2, mfc=c, mec="white", mew=0.5, zorder=3)
    else:
        ax.plot(x, s, "s", ms=3.8, mfc="white", mec=c, mew=0.9, zorder=3)

ax.plot([], [], "o", ms=4.2, mfc=ARR, mec="white", label=f"Activation energy at the kink ({n['arr']} pairs)")
ax.plot([], [], "s", ms=3.8, mfc="white", mec=FIT, mew=0.9, label=f"Fit including tunnelling ({n['fit']} pairs)")
from matplotlib.patches import Patch
h, l = ax.get_legend_handles_labels()
h += [Patch(color="#000000", alpha=0.16, lw=0), Patch(color="#000000", alpha=0.06, lw=0)]
l += ["Sum within 0.1 eV of the gap (pass)", "Within 0.2 eV (borderline)"]
ax.legend(h, l, loc="upper left", frameon=False, fontsize=6.5, handletextpad=0.3, borderaxespad=0.3)
ax.set_xlim(lo, hi); ax.set_ylim(-0.03, hi)
ax.set_xlabel("Band gap of the channel, Eg (eV)")
ax.set_ylabel("Reported barrier sum, φn + φp (eV)")
ax.set_aspect("equal")
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
fig.tight_layout(pad=0.3)
fig.savefig(OUT + ".png", dpi=300)
fig.savefig(OUT + ".pdf")
print(n, len(rows))
