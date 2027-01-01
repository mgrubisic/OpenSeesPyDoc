"""Figures of the ReinforcingSteel page.

    python plot_reinforcing_steel.py FOLDER

FOLDER contains an OpenSeesPy module (opensees.pyd or opensees.so) with the updated
ReinforcingSteel. The curves of the original version and of the other materials are
calculated with the installed openseespy. Each version runs in its own process.
"""

import json
import math
import os
import random
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def worker(folder, job_file, out_file):
    """Strain histories of all the jobs with one OpenSeesPy module."""
    if folder:
        sys.path.insert(0, folder)
        import opensees as ops
    else:
        import openseespy.opensees as ops
    with open(job_file) as f:
        jobs = json.load(f)
    out = {}
    for k, (args, strains) in enumerate(jobs):
        ops.wipe()
        ops.uniaxialMaterial(args[0], 1, *args[1:])
        ops.testUniaxialMaterial(1)
        res = np.empty((2, len(strains)))
        for i, e in enumerate(strains):
            ops.setStrain(e)
            res[:, i] = ops.getStress(), ops.getTangent()
        out[str(k)] = res
    np.savez(out_file, **out)


if len(sys.argv) > 1 and sys.argv[1] == "--worker":
    worker(*sys.argv[2:])
    sys.exit()

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

UPDATED = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else None
if UPDATED is None:
    sys.exit(__doc__)

BLUE, VERMILION, TEAL, PURPLE, AMBER = "#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00"
GREY, BLACK = "#6E6E6E", "#222222"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8.8,
    "axes.edgecolor": "#444444", "axes.linewidth": 0.85, "axes.labelsize": 9.0,
    "axes.titlesize": 9.5, "axes.titleweight": "semibold", "axes.titlepad": 7.0,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.axisbelow": True, "grid.color": "#EAEAEA", "grid.linewidth": 0.7,
    "xtick.labelsize": 8.3, "ytick.labelsize": 8.3,
    "legend.framealpha": 0.94, "legend.edgecolor": "#CCCCCC", "legend.fontsize": 7.8,
    "svg.fonttype": "path", "svg.hashsalt": "ReinforcingSteel",
})

FY, FU, ES, ESH, EPS_SH, EPS_U = 420.0, 630.0, 200000.0, 8000.0, 0.010, 0.100
STEEL = ("ReinforcingSteel", FY, FU, ES, ESH, EPS_SH, EPS_U)
B_LIN = (FU - FY) / (ES * (EPS_U - FY / ES))
STEELDRC = ("SteelDRC", ES, FY, EPS_U, FU, EPS_SH, "-Psh", 3.21)
STEEL4 = ("Steel4", FY, ES, "-kin", B_LIN, 18.0, 0.925, 0.15, "-ult", FU, 20.0)
STEEL02 = ("Steel02", FY, ES, B_LIN, 18.0, 0.925, 0.15)
CYCLES = [0.005, -0.005, 0.01, -0.01, 0.02, -0.02, 0.03, -0.03, 0.04, -0.04, 0.0]


def run(jobs, updated=True):
    """Stress and tangent of each (material, strain history)."""
    with tempfile.TemporaryDirectory() as tmp:
        job_file, out_file = os.path.join(tmp, "jobs.json"), os.path.join(tmp, "out.npz")
        with open(job_file, "w") as f:
            json.dump([(a, [float(x) for x in e]) for a, e in jobs], f)
        subprocess.run([sys.executable, os.path.abspath(__file__), "--worker",
                        UPDATED if updated else "", job_file, out_file], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        with np.load(out_file) as z:
            return [z[str(k)] for k in range(len(jobs))]


def history(targets, step):
    cur, out = 0.0, [0.0]
    for tgt in targets:
        n = max(1, int(round(abs(tgt - cur) / step)))
        out.extend(cur + (tgt - cur) * i / n for i in range(1, n + 1))
        cur = tgt
    return np.array(out)


def white_noise(n=200, amplitude=0.04, steps=25, seed=298650):
    rng, cur, out = random.Random(seed), 0.0, [0.0]
    for _ in range(n):
        tgt = rng.uniform(-amplitude, amplitude)
        out.extend(cur + (tgt - cur) * k / steps for k in range(1, steps + 1))
        cur = tgt
    return np.array(out)


def axes(ax, title, xlim=None, ylim=None, xlabel="Strain [%]", ylabel="Stress [MPa]"):
    ax.axhline(0.0, color="#999999", linewidth=0.7, zorder=1)
    ax.axvline(0.0, color="#999999", linewidth=0.7, zorder=1)
    ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
    if xlim:
        ax.set(xlim=xlim, ylim=ylim)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, name), metadata={"Date": None})
    plt.close(fig)
    print("Saved", name)


def fig_backbone():
    et, ec = np.linspace(0.0, 0.12, 600), np.linspace(0.0, -0.06, 300)
    near = np.linspace(0.0095, 0.0108, 300)
    edge = [("Plateau to 1 %", STEEL, BLUE, "-"),
            (r"No plateau ($\varepsilon_{sh}=f_y/E_s$)", STEEL[:5] + (FY / ES, EPS_U), TEAL, "--"),
            (r"$E_{sh}=500$ MPa", STEEL[:4] + (500.0, EPS_SH, EPS_U), VERMILION, "-."),
            (r"$f_u=f_y$, $E_{sh}=0$", ("ReinforcingSteel", FY, FY, ES, 0.0, EPS_SH, EPS_U), GREY, ":")]
    new = run([(STEEL, et), (STEEL, ec), (STEEL, near)] + [(a, et) for _, a, _, _ in edge])
    others = [("SteelDRC", STEELDRC, TEAL, "--"), ("Steel4", STEEL4, VERMILION, "-."),
              ("Steel02", STEEL02, GREY, ":")]
    old = run([(STEEL, near)] + [(a, e) for _, a, _, _ in others for e in (et, ec)], updated=False)

    fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.2))
    a.plot(et * 100, new[0][0], color=BLUE, lw=2.0, label="ReinforcingSteel (updated)")
    a.plot(ec * 100, new[1][0], color=BLUE, lw=2.0)
    for k, (name, _, color, ls) in enumerate(others):
        a.plot(et * 100, old[1 + 2 * k][0], color=color, lw=1.4, ls=ls, label=name)
        a.plot(ec * 100, old[2 + 2 * k][0], color=color, lw=1.4, ls=ls)
    axes(a, "(a) Monotonic tension and compression", (-6.2, 12.2), (-760, 740))
    a.legend(loc="lower right")

    for (name, _, color, ls), r in zip(edge, new[3:]):
        b.plot(et * 100, r[0], color=color, lw=1.6, ls=ls, label=name)
    axes(b, "(b) Special cases of the backbone", (0.0, 12.2), (0.0, 680))
    b.legend(loc="lower left", bbox_to_anchor=(0.06, 0.02))
    ins = b.inset_axes([0.64, 0.12, 0.34, 0.36])
    ins.plot(near * 100, old[0][1] / 1000, color=VERMILION, lw=1.3, ls="--", label="original")
    ins.plot(near * 100, new[2][1] / 1000, color=BLUE, lw=1.5, label="updated")
    ins.set_title(r"Tangent at $\varepsilon_{sh}$ [GPa]", fontsize=7.5, fontweight="normal", pad=3)
    ins.tick_params(labelsize=6.8)
    ins.legend(fontsize=6.5, loc="lower right")
    save(fig, "backbone_comparison.svg")


def fig_cyclic():
    cyc = history(CYCLES, 4e-4)
    iso = history([s * e for e in (0.004, 0.006, 0.008, 0.010, 0.012) for s in (1, -1)] + [0.04], 2e-4)
    long = STEEL[:5] + (0.02, EPS_U)
    new = run([(STEEL, cyc), (long, iso), (long + ("-IsoHard", 4.3, 0.01), iso)])
    old = run([(STEELDRC, cyc), (STEEL02, cyc)], updated=False)

    fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.2))
    a.plot(cyc * 100, old[1][0], color=GREY, lw=1.1, ls=":", label="Steel02")
    a.plot(cyc * 100, old[0][0], color=TEAL, lw=1.2, ls="--", label="SteelDRC")
    a.plot(cyc * 100, new[0][0], color=BLUE, lw=1.6, label="ReinforcingSteel (updated)")
    axes(a, r"(a) Cycles of $\pm$0.5 % to $\pm$4 %", (-4.5, 4.5), (-960, 720))
    a.legend(loc="lower right")
    b.plot(iso * 100, new[1][0], color=GREY, lw=1.3, ls="--", label="without -IsoHard")
    b.plot(iso * 100, new[2][0], color=BLUE, lw=1.6, label="-IsoHard 4.3 0.01")
    axes(b, r"(b) -IsoHard, steel with $\varepsilon_{sh}$ = 2 %", (-1.4, 4.1), (-620, 600))
    b.legend(loc="lower right")
    save(fig, "cyclic_comparison.svg")


def dhakal_maekawa(strain, lsr, backbone):
    """Equations (2) and (3) of Dhakal and Maekawa (2002) with alpha = 1, in natural coordinates.
    backbone(e) is the natural stress without buckling at the natural strain e < 0."""
    ey, fy = math.log(1.0 + FY / ES), FY * (1.0 + FY / ES)
    lam = math.sqrt(2000.0 * ey) * lsr
    e_star = -max(7.0, 55.0 - 2.3 * lam) * ey
    f_star_l = backbone(e_star)
    f_star = min(-0.2 * fy, f_star_l * min(1.0, 1.1 - 0.016 * lam))
    e = math.log(1.0 + strain)
    f = backbone(e)
    if e >= e_star:
        f *= 1.0 - (1.0 - f_star / f_star_l) * (e + ey) / (e_star + ey)
    else:
        f = max(f, min(-0.2 * fy, f_star - 0.02 * fy / ey * (e - e_star)))
    return f * math.exp(-e)


def fig_buckling():
    ec = np.linspace(0.0, -0.08, 401)
    points = ec[50::50]
    slender = [(5.0, TEAL), (8.0, BLUE), (12.0, VERMILION), (15.0, PURPLE)]
    ga = history([0.03, -0.04], 4e-4)
    cases = [(0.7, 0.0, VERMILION, "-"), (1.0, 0.0, BLUE, "-"), (1.5, 0.0, TEAL, "-"),
             (2.0, 0.0, PURPLE, "-"), (1.0, 0.5, AMBER, "--")]
    new = run([(STEEL, ec), (STEEL, ga)]
              + [(STEEL + ("-DMBuck", l, 1.0), ec) for l, _ in slender]
              + [(STEEL + ("-GABuck", 10.0, be, r, 0.5), ga) for be, r, _, _ in cases])
    old = run([(STEEL + ("-DMBuck", 12.0, 1.0), ec)], updated=False)

    # stress without buckling at the strains of the equations
    grid = [math.exp(-max(7.0, 55.0 - 2.3 * math.sqrt(2000.0 * math.log(1.0 + FY / ES)) * l)
                     * math.log(1.0 + FY / ES)) - 1.0 for l, _ in slender] + list(points)
    table = {round(math.log(1.0 + e), 12): r[0][-1] * (1.0 + e)
             for e, r in zip(grid, run([(STEEL, [e]) for e in grid]))}

    fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.2))
    a.plot(ec * 100, new[0][0], color=BLACK, lw=1.4, ls=":", label="no buckling")
    largest = 0.0
    for (l, color), r in zip(slender, new[2:]):
        a.plot(ec * 100, r[0], color=color, lw=1.7, label=f"L/D = {l:.0f}")
        eq = np.array([dhakal_maekawa(e, l, lambda x: table[round(x, 12)]) for e in points])
        largest = max(largest, abs(eq - r[0][50::50]).max())
        a.scatter(points * 100, eq, color=color, s=20, zorder=5, edgecolors="white", linewidths=0.5)
    print("Largest difference from the equations of Dhakal and Maekawa: %.1e MPa" % largest)
    a.plot(ec * 100, old[0][0], color=VERMILION, lw=1.1, ls="--", label="L/D = 12, original")
    axes(a, "(a) -DMBuck in monotonic compression", (-8.3, 0.3), (-960, 40))
    a.legend(loc="lower right", ncol=2)
    b.plot(ga * 100, new[1][0], color=BLACK, lw=1.3, ls=":", label="no buckling (r = 1)")
    for (be, r_, color, ls), r in zip(cases, new[6:]):
        b.plot(ga * 100, r[0], color=color, lw=1.6, ls=ls, label=rf"$\beta$ = {be}, r = {r_}")
    axes(b, r"(b) -GABuck, L/D = 10, $\gamma$ = 0.5", (-4.3, 3.3), (-740, 620))
    b.legend(loc="upper left")
    save(fig, "buckling_models.svg")


def fig_fatigue():
    fat = history([0.03, -0.03] * 13, 1e-3)
    jump = history([-0.03, 0.03, -0.02], 5e-4)
    dm = STEEL + ("-DMBuck", 10.0, 1.0)
    cm = STEEL + ("-CMFatigue", 0.26, 0.506)
    new = run([(cm + (0.0,), fat), (cm + (0.389,), fat), (dm, jump)])
    old = run([(dm, jump)], updated=False)
    k = int(abs(np.diff(old[0][0])).argmax())
    print("Largest step of the stress with -DMBuck: original %.0f MPa, updated %.0f MPa"
          % (abs(np.diff(old[0][0])).max(), abs(np.diff(new[2][0])).max()))

    fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.2))
    a.plot(fat * 100, new[0][0], color=TEAL, lw=1.3, ls="--", label="Cd = 0, fracture only")
    a.plot(fat * 100, new[1][0], color=BLUE, lw=1.1, label="Cd = 0.389, degradation and fracture")
    axes(a, r"(a) -CMFatigue, Cf = 0.26, $\alpha$ = 0.506, cycles of $\pm$3 %", (-3.4, 3.4), (-960, 680))
    a.legend(loc="lower right")
    b.plot(jump * 100, old[0][0], color=VERMILION, lw=1.3, ls="--", label="original")
    b.plot(jump * 100, new[2][0], color=BLUE, lw=1.8, label="updated")
    b.annotate("jump of %.0f MPa\nin the original" % abs(old[0][0][k + 1] - old[0][0][k]),
               xy=(jump[k] * 100, (old[0][0][k] + old[0][0][k + 1]) / 2), xytext=(0.5, 120),
               arrowprops=dict(arrowstyle="->", color=BLACK, lw=0.9), fontsize=8.0)
    axes(b, r"(b) -DMBuck, L/D = 10: $-$3 %, +3 %, $-$2 %", (-3.4, 3.4), (-700, 700))
    b.legend(loc="lower right")
    save(fig, "fatigue_and_fixes.svg")


def fig_white_noise():
    hist = [history(CYCLES, 2e-4), white_noise()]
    opts = [("-DMBuck 10 0.9", ("-DMBuck", 10.0, 0.9), BLUE),
            ("-GABuck 10 1.0 0.3 0.5 -IsoHard 4.3 0.05",
             ("-GABuck", 10.0, 1.0, 0.3, 0.5, "-IsoHard", 4.3, 0.05), TEAL)]
    new = run([(STEEL + o, h) for o in [()] + [x[1] for x in opts] for h in hist])
    fig, ax = plt.subplots(3, 2, figsize=(10.2, 9.0))
    for c, title in enumerate(("(a) Increasing cycles", "(b) White noise, 200 pulses, 5000 steps")):
        axes(ax[0, c], title, xlabel="Step", ylabel="Strain [%]")
        ax[0, c].plot(hist[c] * 100, color=BLACK, lw=(1.0, 0.65)[c])
    for r, (name, _, color) in enumerate(opts):
        for c in range(2):
            q, lw = ax[r + 1, c], (1.3, 0.55)[c]
            q.plot(hist[c] * 100, new[c][0], color="#9A9A9A", lw=lw, ls=("--", "-")[c], label="without options")
            q.plot(hist[c] * 100, new[2 * (r + 1) + c][0], color=color, lw=lw, label=name)
            axes(q, "(%s) %s, %s" % ("cdef"[2 * r + c], name.split()[0] + (" and -IsoHard" if r else ""),
                                    ("increasing cycles", "white noise")[c]), (-4.4, 4.4), (-960, 720))
            q.legend(loc="lower right").get_lines()[0].set_linewidth(1.3)
            q.get_legend().get_lines()[1].set_linewidth(1.5)
    save(fig, "white_noise.svg")


if __name__ == "__main__":
    fig_backbone()
    fig_cyclic()
    fig_buckling()
    fig_fatigue()
    fig_white_noise()
