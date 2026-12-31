"""Figures of the cyclic rules of Concrete04 (Martinez-Rueda and Elnashai, 1997), as SVG files.
Needs an OpenSeesPy build with the option '-cyclic'. Compression is negative."""
import os
import random
from statistics import NormalDist

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import openseespy.opensees as ops

HERE = os.path.dirname(os.path.abspath(__file__))
NEW, OLD, THIRD, GRAY = "#257de0", "#e8641b", "#009e73", "#777777"
RULE = ("-cyclic", "MartinezRueda")
UNCONFINED = (30.0, 0.002, 0.01, 27386.0)      # fc, epsc, epscu, Ec
CONFINED = (39.0, 0.005, 0.04, 27386.0)
plt.rcParams.update({
    "font.size": 9, "axes.grid": True, "grid.color": "#e6e6e6", "axes.axisbelow": True, "lines.linewidth": 1.4,
    "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 9.5, "legend.frameon": False,
    "legend.fontsize": 8, "mathtext.fontset": "dejavusans", "svg.hashsalt": "Concrete04"})


def path(targets, n=200, start=0.0):
    out = [start]
    for t in targets:
        out += [start + (t - start) * i / n for i in range(1, n + 1)]
        start = t
    return out


def response(c, strains, fct=0.0, et=0.0, beta=0.1, rule=RULE):
    ops.wipe()
    fc, ec, ecu, Ec = c
    ops.uniaxialMaterial("Concrete04", 1, -fc, -ec, -ecu, Ec, fct, et, beta, *rule)
    ops.testUniaxialMaterial(1)
    out = []
    for e in strains:
        ops.setStrain(e)
        out.append(ops.getStress())
    return out


def permil(x):
    return [1000.0 * v for v in x]


def label(a, title, unit="MPa"):
    a.set_title(title, loc="left")
    a.set_xlabel("Strain (‰)")
    a.set_ylabel(f"Stress ({unit})")


def legend_below(f, a):
    f.legend(*a.get_legend_handles_labels(), loc="outside lower center", ncols=3)


def save(f, name):
    f.savefig(os.path.join(HERE, name), metadata={"Date": None})
    plt.close(f)


def dot(a, x, y, text, dx, dy, **kw):
    a.plot([1000 * x], [y], "o", ms=5, color="#222222", zorder=5)
    a.annotate(text, (1000 * x, y), (dx, dy), textcoords="offset points", fontsize=9.5, **kw)


def rules():
    c, eun = UNCONFINED, -0.004
    f, (a, b) = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
    x = path([-0.0055], 400)
    env = response(c, x)
    for p in (a, b):
        p.plot(permil(x), env, color=GRAY, ls="--", lw=1.1, label="envelope (Popovics)")
    # complete unloading and reloading
    down, up = path([eun, 0.0], 4000), path([-0.0055], 5500)
    s = response(c, down + up)
    a.plot(permil(down + up), s, color=NEW, label="response")
    n = len(down)
    epl = next(e for e, v in zip(down[4001:], s[4001:n]) if v >= 0.0)
    fnew = s[n + up.index(min(up, key=lambda e: abs(e - eun)))]
    after = [(e, v) for e, v in zip(up, s[n:]) if e < eun]
    ere = next((e, v) for e, v in after if abs(v - env[round(-e / 0.0055 * 400)]) < 0.004)
    dot(a, eun, s[4000], r"$(\varepsilon_{un}, f_{un})$", -8, -22, ha="right")
    dot(a, epl, 0.0, r"$\varepsilon_{pl}$", -8, 7, ha="right")
    dot(a, eun, fnew, r"$f_{new}$", -5, 6, ha="right")
    dot(a, *ere, r"$\varepsilon_{re}$", -7, -11, ha="right")
    label(a, "(a) Complete unloading and reloading")
    # partial unloading
    ero = -0.0029
    y = path([eun, ero, -0.0055], 1000)
    s = response(c, y)
    b.plot(permil(y), s, color=NEW, label="response")
    dot(b, eun, s[1000], r"$(\varepsilon_{un}, f_{un})$", -8, -22, ha="right")
    dot(b, ero, s[2000], r"$\varepsilon_{ro}$", 8, 2)
    label(b, "(b) Partial unloading and reloading")
    for p in (a, b):
        p.set_ylim(-34, 5)
    legend_below(f, a)
    save(f, "cyclic_rules.svg")


def compare():
    f, p = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
    for a, c, t, title in (
            (p[0], UNCONFINED, (1, 0, 2, 0, 3, 0, 4.5, 0, 6), "(a) Unconfined, fc = 30 MPa"),
            (p[1], CONFINED, (2.5, 0, 5, 0, 8, 0, 12, 0, 17, 0, 20), "(b) Confined, fc = 39 MPa, epsc = 5 ‰")):
        x = path([-v / 1000 for v in t])
        a.plot(permil(x), response(c, x, rule=()), color=OLD, lw=1.1, label="KarsanJirsa (default)")
        a.plot(permil(x), response(c, x), color=NEW, label="MartinezRueda")
        label(a, title)
    p[1].set_xticks(range(-20, 1, 5))
    legend_below(f, p[1])
    save(f, "cyclic_response.svg")


def tension():
    f, (a, b) = plt.subplots(1, 2, figsize=(8, 3.3), layout="constrained")
    x = path([0.0002, 0.0, 0.0005, 0.0, 0.0012])
    a.plot(permil(x), response(CONFINED, x, 2.2, 0.001), color=NEW, label="et = 0.001, beta = 0.1")
    x = path([0.0012], 2400)
    a.plot(permil(x), response(CONFINED, x, 2.2), color=OLD, label="et = 0")
    label(a, "(a) Tension without previous compression")
    a.legend(loc="upper right")
    for r, color in ((0.3, NEW), (0.8, OLD), (1.5, THIRD)):
        e = -r * CONFINED[1]
        x = path([e, 0.0], 4000)
        s = response(CONFINED, x, 2.2)
        b.plot(permil(x[4000:]), s[4000:], color=color, label=f"unloaded from {r:g} epsc")
    b.set_ylim(-6, 6)
    label(b, "(b) Tension after compression, et = 0")
    b.legend(loc="upper left")
    save(f, "cyclic_tension.svg")


def white_noise():
    """Protocol and material of https://openseesdigital.com/white-noise/uniaxial/ (M. H. Scott)"""
    c, ey = (4.0, 0.002, 1.0, 3600.0), 0.0015
    peaks = path([s * v * ey for v in (.5, .5, 1, 1, 1.5, 1.5, 2, 2, 3, 3, 4, 4) for s in (1, -1)] + [0.0], 160)
    rng = random.Random(298650)
    x = [NormalDist().inv_cdf(rng.random()) * min(1, i / 50, (200 - i) / 50) for i in range(1, 201)]
    top = max(abs(v) for v in x)
    noise = path([4 * ey * v / top for v in x], 25)
    f, p = plt.subplots(2, 2, figsize=(8, 5.6), layout="constrained", height_ratios=(1, 1.5))
    for j, (e, title) in enumerate(((peaks, "(a) Increasing amplitudes"), (noise, "(b) White noise, seed 298650"))):
        n = 160 if j == 0 else 25
        p[0, j].plot([i / n for i in range(len(e))][::n], [v / ey for v in e][::n], color="#444444", lw=0.9)
        p[0, j].set_title(title, loc="left")
        p[0, j].set_xlabel("Half-cycle" if j == 0 else "Pulse")
        p[0, j].set_ylabel(r"Strain / $\varepsilon_y$")
        p[1, j].plot(permil(e), response(c, e, rule=()), color=OLD, lw=1.0, label="KarsanJirsa (default)")
        p[1, j].plot(permil(e), response(c, e), color=NEW, lw=1.0, label="MartinezRueda")
        label(p[1, j], "", "ksi")
    legend_below(f, p[1, 0])
    save(f, "cyclic_white_noise.svg")


if __name__ == "__main__":
    rules()
    compare()
    tension()
    white_noise()
