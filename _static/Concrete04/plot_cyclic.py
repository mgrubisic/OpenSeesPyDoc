"""Generate publication-quality SVG figures for the Concrete04 cyclic rules
(Martinez-Rueda and Elnashai, 1997).

Uses the compiled C++ Concrete04 class via an OpenSeesPy build that supports
'-cyclic MartinezRueda', or falls back to the local C++ Concrete04 DLL harness
in C:/Github/Concrete04_MartinezRueda_prikazi/lokalni_materijal.

All stress-strain plots use the OpenSees sign convention (compression negative,
tension positive). Dimensionless degradation/energy plots use positive
compressive strain magnitudes |eps| / |eps_c|.
"""
import math
import os
import random
import shutil
import sys
from statistics import NormalDist

import numpy as np
import openpyxl
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

# ---------------------------------------------------------------------------
# Backend: prefer openseespy if it supports '-cyclic', else local C++ DLL
# ---------------------------------------------------------------------------
def _load_ops():
    try:
        import openseespy.opensees as ops
        ops.wipe()
        ops.uniaxialMaterial(
            "Concrete04", 1, -30.0, -0.002, -0.01, 27386.0, "-cyclic", "MartinezRueda"
        )
        ops.wipe()
        return ops
    except Exception:
        dll_dir = r"C:\Github\Concrete04_MartinezRueda_prikazi\lokalni_materijal"
        if os.path.isdir(dll_dir) and dll_dir not in sys.path:
            sys.path.insert(0, dll_dir)
        import opensees as ops
        return ops


ops = _load_ops()

HERE = os.path.dirname(os.path.abspath(__file__))
DOC_FIG_DIR = (
    r"C:\Github\OpenSeesDocumentation\source\user\manual\material"
    r"\uniaxialMaterials\figures\Concrete04"
)

# Colorblind-safe Okabe-Ito-based palette with high contrast on white.
# Solid light pastel tints (instead of alpha transparency) ensure consistent
# rendering across browsers, ReadTheDocs, Inkscape, and PDF/SVG rasterizers.
BLUE = "#0072B2"       # MartinezRueda (primary)
BLUE_TINT = "#DFEEF8"  # Solid light blue tint for shaded hysteretic loops
VERMILION = "#D55E00"  # KarsanJirsa / literal paper rule
TEAL = "#009E73"       # Secondary / common-point / third curve
SLATE = "#6E6E6E"      # Monotonic envelope / secondary guides
CHARCOAL = "#222222"   # Dark ink / markers / signal
GRID = "#EAEAEA"
SPINE = "#444444"

RULE = ("-cyclic", "MartinezRueda")
UNCONFINED = (30.0, 0.002, 0.010, 27386.0)   # fc, epsc, epscu, Ec (MPa)
CONFINED = (39.0, 0.005, 0.040, 27386.0)
# Concretes of the comparison with SeismoStruct (no crushing), tension in MPa
SS_UNCONFINED = (28.0, 0.002, 0.5, 24870.0)
SS_CONFINED = (33.6, 0.004, 0.5, 24870.0)
SS_FCT = 2.2

plt.rcParams.update({
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "savefig.facecolor": "#FFFFFF",
    "font.family": "DejaVu Sans",
    "font.size": 8.8,
    "text.color": "#1A1A1A",
    "axes.edgecolor": SPINE,
    "axes.linewidth": 0.85,
    "axes.labelcolor": "#1A1A1A",
    "axes.labelsize": 9.0,
    "axes.titlesize": 9.5,
    "axes.titleweight": "semibold",
    "axes.titlepad": 7.0,
    "xtick.color": "#333333",
    "ytick.color": "#333333",
    "xtick.labelsize": 8.3,
    "ytick.labelsize": 8.3,
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "xtick.major.size": 3.5,
    "ytick.major.size": 3.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": GRID,
    "grid.linewidth": 0.75,
    "axes.axisbelow": True,
    "lines.linewidth": 1.55,
    "lines.solid_joinstyle": "round",
    "lines.solid_capstyle": "round",
    "legend.frameon": False,
    "legend.fontsize": 8.2,
    "mathtext.fontset": "dejavusans",
    "svg.fonttype": "path",
    "svg.hashsalt": "Concrete04_MR1997_v3",
})


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def path(targets, n=250, start=0.0):
    out = [start]
    for t in targets:
        out.extend(start + (t - start) * i / n for i in range(1, n + 1))
        start = t
    return np.asarray(out, dtype=float)


def response(c, strains, fct=0.0, et=0.0, beta=0.1, rule=RULE):
    ops.wipe()
    fc, ec, ecu, Ec = c
    ops.uniaxialMaterial("Concrete04", 1, -fc, -ec, -ecu, Ec, fct, et, beta, *rule)
    ops.testUniaxialMaterial(1)
    out = np.empty(len(strains), dtype=float)
    for i, e in enumerate(strains):
        ops.setStrain(float(e))
        out[i] = ops.getStress()
    return out


def once(x, s):
    """Stress without the parts that retrace a line in compression, so that a
    dashed line stays dashed where unloading and reloading coincide."""
    out, largest, lowest = np.array(s, dtype=float), 0.0, 0.0
    for i, e in enumerate(-np.asarray(x)):
        if e > largest + 1e-12:
            largest = lowest = e
        elif e < lowest:
            lowest = e
        else:
            out[i] = np.nan
    return out


def popovics_mag(c, e_pos, scale=1.0):
    """Popovics curve magnitude (positive in compression)."""
    fc, ec, _, Ec = c
    r = Ec / (Ec - fc / ec)
    x = np.asarray(e_pos, dtype=float) / (scale * ec)
    return scale * fc * x * r / (r - 1.0 + np.power(x, r))


def mander_epl_mag(c, e_pos):
    """Mander et al. (1988) Eq. (8) plastic strain magnitude (positive)."""
    fc, ec, _, Ec = c
    f = float(popovics_mag(c, e_pos))
    a = max(ec / (ec + e_pos), 0.09 * e_pos / ec)
    ea = a * math.sqrt(e_pos * ec)
    return e_pos - (e_pos + ea) * f / (f + Ec * ea)


def measure_epl_mag(c, e_pos):
    """Measure plastic strain magnitude directly from the compiled C++ Concrete04."""
    fc, ec, _, Ec = c
    ops.wipe()
    ops.uniaxialMaterial("Concrete04", 1, -fc, -ec, -1.0, Ec, 0.0, 0.0, 0.1, *RULE)
    ops.testUniaxialMaterial(1)
    ops.setStrain(-float(e_pos))
    e_probe = e_pos * (1.0 - 1e-6)
    ops.setTrialStrain(-float(e_probe))
    s = -ops.getStress()
    k = ops.getTangent()
    return e_probe - 2.0 * s / k if k > 0.0 else 0.0


def find_e35_mag(c):
    fc, ec, _, _ = c
    lo, hi = 0.0, ec
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if popovics_mag(c, mid) < 0.35 * fc:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def zero_axes(ax, horiz=True, vert=True):
    if horiz:
        ax.axhline(0.0, color="#BBBBBB", lw=0.75, zorder=0.5)
    if vert:
        ax.axvline(0.0, color="#BBBBBB", lw=0.75, zorder=0.5)


def label_axes(ax, title, xlabel="Strain (‰)", ylabel="Stress (MPa)"):
    ax.set_title(title, loc="left")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def dot(ax, x_pm, y, text, dx, dy, ha="left", va="center", arrow=False,
        color=CHARCOAL, fontsize=8.6):
    ax.plot(
        [x_pm], [y], "o", ms=4.8, mfc="#FFFFFF", mec=color, mew=1.45, zorder=7
    )
    kw = dict(
        xytext=(dx, dy),
        textcoords="offset points",
        fontsize=fontsize,
        color=color,
        ha=ha,
        va=va,
        zorder=8,
    )
    if arrow:
        kw["arrowprops"] = dict(
            arrowstyle="-", color="#666666", lw=0.8, shrinkA=1, shrinkB=4
        )
    ax.annotate(text, (x_pm, y), **kw)


def dir_arrow(ax, x1, y1, x2, y2, color=BLUE):
    arr = FancyArrowPatch(
        (x1, y1),
        (x2, y2),
        arrowstyle="-|>",
        mutation_scale=11.0,
        lw=1.35,
        color=color,
        zorder=6,
    )
    ax.add_patch(arr)


def save_svg(fig, name):
    out_local = os.path.join(HERE, name)
    fig.savefig(out_local, format="svg", metadata={"Date": None})
    if os.path.isdir(DOC_FIG_DIR):
        shutil.copy2(out_local, os.path.join(DOC_FIG_DIR, name))
    plt.close(fig)
    print(f"Saved {name}")


# ---------------------------------------------------------------------------
# Figure 1: cyclic_response.svg — Default (KarsanJirsa) vs MartinezRueda
# ---------------------------------------------------------------------------
def make_cyclic_response():
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.85), layout="constrained")
    configs = [
        (
            axes[0],
            UNCONFINED,
            (1.0, 0.0, 2.0, 0.0, 3.0, 0.0, 4.5, 0.0, 6.0),
            r"(a) Unconfined ($f'_c = -30\ \mathrm{MPa},\ \varepsilon_c = -2$‰)",
            -6.2,
            (-32.2, 2.2),
            (4.5, 6),
        ),
        (
            axes[1],
            CONFINED,
            (2.5, 0.0, 5.0, 0.0, 8.0, 0.0, 12.0, 0.0, 17.0, 0.0, 20.0),
            r"(b) Confined ($f'_{cc} = -39\ \mathrm{MPa},\ \varepsilon_{cc} = -5$‰)",
            -20.6,
            (-41.5, 2.5),
            (17.0, 8),
        ),
    ]

    for ax, c, targets, title, xmin, ylim, (shade_eun, seg_idx) in configs:
        zero_axes(ax, horiz=True, vert=True)
        e_env = np.linspace(0.0, -xmin * 1e-3, 400)
        ax.plot(
            -e_env * 1e3,
            -popovics_mag(c, e_env),
            color=SLATE,
            ls="--",
            lw=1.05,
            label="Popovics envelope",
            zorder=1.5,
        )

        n_seg = 250
        x = path([-v * 1e-3 for v in targets], n=n_seg)
        s_kj = response(c, x, rule=())
        s_mr = response(c, x, rule=RULE)

        # Highlight one full unloading-reloading loop with a solid light tint
        i0 = (seg_idx + 1) * n_seg
        i1 = (seg_idx + 2) * n_seg
        i2 = (seg_idx + 3) * n_seg
        e_un = x[i0:i1 + 1]
        s_un = s_mr[i0:i1 + 1]
        e_re_all = x[i1:i2 + 1]
        s_re_all = s_mr[i1:i2 + 1]
        mask = e_re_all >= -shade_eun * 1e-3
        e_loop = np.concatenate([e_un, e_re_all[mask]]) * 1e3
        s_loop = np.concatenate([s_un, s_re_all[mask]])
        ax.fill(
            e_loop,
            s_loop,
            facecolor=BLUE_TINT,
            edgecolor="none",
            zorder=0.8,
            label="Hysteretic loop area (MartinezRueda)",
        )

        ax.plot(
            x * 1e3,
            once(x, s_kj),
            color=VERMILION,
            ls="--",
            lw=1.25,
            label="KarsanJirsa (default, zero loop area)",
            zorder=2.5,
        )
        ax.plot(
            x * 1e3,
            s_mr,
            color=BLUE,
            lw=1.6,
            label="MartinezRueda",
            zorder=3.5,
        )

        ax.set_xlim(xmin, 0.35)
        ax.set_ylim(*ylim)
        label_axes(ax, title)

    axes[1].set_xticks(range(-20, 1, 5))
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles, labels, loc="outside lower center", ncols=2, columnspacing=1.8
    )
    save_svg(fig, "cyclic_response.svg")


# ---------------------------------------------------------------------------
# Figure 2: cyclic_rules.svg — Complete cycle anatomy + Partial unloading
# ---------------------------------------------------------------------------
def make_cyclic_rules():
    c = UNCONFINED
    eun = -0.004
    eun_pos = -eun
    epl_pos = measure_epl_mag(c, eun_pos)
    epl = -epl_pos
    fun = -float(popovics_mag(c, eun_pos))
    fcp = -float(popovics_mag(c, eun_pos, scale=0.9))
    eret_pos = 0.5 * (eun_pos + (0.00273 + 1.2651 * eun_pos / c[1]) * c[1])
    eret = -eret_pos
    fret = -float(popovics_mag(c, eret_pos))

    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(9.2, 4.15), layout="constrained")

    # ---- Panel (a): Complete unloading and reloading ----
    zero_axes(ax_a, horiz=True, vert=True)
    e_env = np.linspace(0.0, 0.0056, 400)
    ax_a.plot(
        -e_env * 1e3,
        -popovics_mag(c, e_env),
        color=SLATE,
        ls="--",
        lw=1.15,
        label="Popovics envelope",
        zorder=1.5,
    )
    ax_a.plot(
        -e_env * 1e3,
        -popovics_mag(c, e_env, scale=0.9),
        color=TEAL,
        ls=":",
        lw=1.25,
        label=r"Common-point curve ($0.9\,f'_c,\ 0.9\,\varepsilon_c$)",
        zorder=1.5,
    )

    down = path([eun, epl], n=800)
    up = path([eun, -0.0055], n=800, start=epl)
    s_all = response(c, np.concatenate([down, up]))
    n_d = len(down)
    s_down, s_up = s_all[:n_d], s_all[n_d:]

    # Solid light tint inside the hysteretic loop
    e_par = down[800:] * 1e3
    s_par = s_down[800:]
    e_lin = np.array([epl, eun]) * 1e3
    s_lin = np.array([0.0, fcp])
    ax_a.fill(
        np.concatenate([e_par, e_lin]),
        np.concatenate([s_par, s_lin]),
        facecolor=BLUE_TINT,
        edgecolor="none",
        zorder=0.8,
    )

    ax_a.plot(down * 1e3, s_down, color=BLUE, lw=1.7, label="Implemented response", zorder=3)
    ax_a.plot(up * 1e3, s_up, color=BLUE, lw=1.7, zorder=3)

    # Direction arrows along unloading parabola & linear reloading
    idx_u = 800 + 360
    dir_arrow(
        ax_a,
        down[idx_u] * 1e3,
        s_down[idx_u],
        down[idx_u + 45] * 1e3,
        s_down[idx_u + 45],
        color=BLUE,
    )
    dir_arrow(
        ax_a,
        (0.56 * epl + 0.44 * eun) * 1e3,
        0.44 * fcp,
        (0.45 * epl + 0.55 * eun) * 1e3,
        0.55 * fcp,
        color=BLUE,
    )

    # Branch callouts in clean whitespace
    ax_a.annotate(
        "unloading\nparabola",
        xy=(down[800 + 490] * 1e3, s_down[800 + 490]),
        xytext=(-3.75, -3.8),
        fontsize=8.0,
        color=BLUE,
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8),
    )
    ax_a.annotate(
        "linear\nreloading",
        xy=((0.60 * epl + 0.40 * eun) * 1e3, 0.40 * fcp),
        xytext=(-1.80, -13.5),
        fontsize=8.0,
        color=BLUE,
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8),
    )

    dot(ax_a, eun * 1e3, fun, r"$(\varepsilon_{un},\, f_{un})$", 4, -22, ha="left", arrow=True)
    dot(ax_a, epl * 1e3, 0.0, r"$(\varepsilon_{pl},\, 0)$", -8, 13, ha="right", arrow=True)
    dot(ax_a, eun * 1e3, fcp, r"$(\varepsilon_{un},\, f_{new})$", -10, 27, ha="right", arrow=True)
    dot(ax_a, eret * 1e3, fret, r"$(\varepsilon_{re},\, f_{re})$", -8, -18, ha="right", arrow=True)

    ax_a.set_xlim(-5.7, 0.35)
    ax_a.set_ylim(-33.5, 4.4)
    label_axes(ax_a, "(a) Complete unloading and reloading")

    # ---- Panel (b): Partial unloading (12% and 50%) vs literal paper rule ----
    zero_axes(ax_b, horiz=True, vert=False)
    e_zoom = np.linspace(0.0022, 0.0052, 300)
    ax_b.plot(
        -e_zoom * 1e3,
        -popovics_mag(c, e_zoom),
        color=SLATE,
        ls="--",
        lw=1.15,
        zorder=1.5,
    )
    ax_b.plot(
        -e_zoom * 1e3,
        -popovics_mag(c, e_zoom, scale=0.9),
        color=TEAL,
        ls=":",
        lw=1.25,
        zorder=1.5,
    )

    for depth_frac, tag_dx, tag_dy in ((0.12, 11, -3), (0.50, 11, 1)):
        ero_pos = eun_pos - depth_frac * (eun_pos - epl_pos)
        ero = -ero_pos
        fro = fun * ((ero_pos - epl_pos) / (eun_pos - epl_pos)) ** 2

        # Literal paper rule: straight to (eun, fcp) then to (eret, fret)
        ax_b.plot(
            np.array([ero, eun, eret]) * 1e3,
            [fro, fcp, fret],
            color=VERMILION,
            ls="--",
            lw=1.35,
            label="Literal paper rule (Eqs. 36–43)" if depth_frac == 0.12 else None,
            zorder=2.5,
        )

        # Implemented response
        y = path([eun, ero, -0.0051], n=400)
        s = response(c, y)
        ax_b.plot(
            y[400:] * 1e3,
            s[400:],
            color=BLUE,
            lw=1.65,
            zorder=3.5,
        )
        pct = int(round(depth_frac * 100))
        dot(
            ax_b,
            ero * 1e3,
            fro,
            rf"$\varepsilon_{{ro}}$ ({pct}%)",
            tag_dx,
            tag_dy,
            ha="left",
            fontsize=8.3,
        )

    dot(ax_b, eun * 1e3, fun, r"$(\varepsilon_{un},\, f_{un})$", 4, -20, ha="left", arrow=True)

    # Place callout in clean upper-left whitespace pointing to negative slope
    ero12 = -(eun_pos - 0.12 * (eun_pos - epl_pos))
    fro12 = fun * (1.0 - 0.12) ** 2
    ax_b.annotate(
        "negative reloading\nstiffness (literal)",
        xy=(0.55 * ero12 * 1e3 + 0.45 * eun * 1e3, 0.55 * fro12 + 0.45 * fcp),
        xytext=(-5.02, -10.5),
        fontsize=8.0,
        color=VERMILION,
        ha="left",
        va="center",
        arrowprops=dict(
            arrowstyle="-|>", color=VERMILION, lw=0.95, connectionstyle="arc3,rad=0.14"
        ),
        zorder=8,
    )
    ax_b.text(
        -5.02,
        -28.5,
        r"scaled by $d = \left(\frac{\varepsilon_{un}-\varepsilon_{ro}}{\varepsilon_{un}-\varepsilon_{pl}}\right)^2$",
        fontsize=8.0,
        color=BLUE,
        ha="left",
        va="center",
        bbox=dict(boxstyle="round,pad=0.32", fc="#F4F9FD", ec=BLUE, lw=0.75),
        zorder=8,
    )

    ax_b.set_xlim(-5.15, -2.25)
    ax_b.set_ylim(-31.5, -2.5)
    label_axes(ax_b, "(b) Partial unloading: depth scaling vs. literal rule")

    h_a, l_a = ax_a.get_legend_handles_labels()
    h_b, l_b = ax_b.get_legend_handles_labels()
    fig.legend(
        h_a + h_b,
        l_a + l_b,
        loc="outside lower center",
        ncols=2,
        columnspacing=1.8,
    )
    save_svg(fig, "cyclic_rules.svg")


# ---------------------------------------------------------------------------
# Figure 3: cyclic_inelastic_stiffness.svg — 3-range epl, stiffness, energy
# ---------------------------------------------------------------------------
def make_inelastic_and_stiffness():
    c = UNCONFINED
    fc, ec, _, Ec = c
    e35 = find_e35_mag(c)

    fig, (ax_a, ax_b, ax_c) = plt.subplots(1, 3, figsize=(10.6, 3.8), layout="constrained")

    # ---- Panel (a): Inelastic strain in three ranges + inset around e35 ----
    x_norm = np.linspace(0.01, 6.0, 320)
    epl_mr = np.array([measure_epl_mag(c, v * ec) / ec for v in x_norm])
    epl_mander = np.array([mander_epl_mag(c, v * ec) / ec for v in x_norm])

    ax_a.axvline(e35 / ec, color="#888888", ls="--", lw=0.85, zorder=1)
    ax_a.axvline(2.5, color="#888888", ls="--", lw=0.85, zorder=1)
    ax_a.plot(
        x_norm, epl_mander, color=SLATE, ls="--", lw=1.25, label="Mander Eq. (8) alone", zorder=2
    )
    ax_a.plot(
        x_norm, epl_mr, color=BLUE, lw=1.65, label="MartinezRueda (3 ranges)", zorder=3
    )

    ax_a.text(e35 / ec + 0.08, 5.10, r"$\varepsilon_{35}$", fontsize=8.0, color="#555555")
    ax_a.text(2.58, 5.10, r"$2.5\,\varepsilon_c$", fontsize=8.0, color="#555555")
    ax_a.text(4.30, 4.45, "High\n(focal pt.)", fontsize=7.6, color="#666666", ha="center", va="top")

    ax_a.set_xlim(0.0, 6.0)
    ax_a.set_ylim(-0.15, 5.55)
    label_axes(
        ax_a,
        r"(a) Inelastic strain $\varepsilon_{pl}$",
        r"$|\varepsilon_{un}| / |\varepsilon_c|$",
        r"$|\varepsilon_{pl}| / |\varepsilon_c|$",
    )
    ax_a.legend(loc="lower right", fontsize=7.6)

    # Compact zoomed inset around e35 positioned cleanly left of x = 2.5
    ins = ax_a.inset_axes([0.11, 0.44, 0.34, 0.38])
    ins.set_facecolor("#FFFFFF")
    q = e35 / ec
    xi = np.linspace(0.90 * q, 1.24 * q, 160)
    yi_impl = np.array([measure_epl_mag(c, v * ec) / ec * 1e3 for v in xi])
    yi_paper = np.array([
        (v * ec - float(popovics_mag(c, v * ec)) / Ec) / ec * 1e3
        if v <= q
        else mander_epl_mag(c, v * ec) / ec * 1e3
        for v in xi
    ])
    ins.plot(xi, yi_paper, color=VERMILION, ls="--", lw=1.05, label="paper")
    ins.plot(xi, yi_impl, color=BLUE, lw=1.35, label="impl.")
    ins.set_title(r"Near $\varepsilon_{35}$ (‰)", fontsize=7.1, pad=2.5, loc="left")
    ins.set_xticks([0.18, 0.21, 0.24])
    ins.tick_params(labelsize=6.4, length=2.0)
    ins.grid(color=GRID, lw=0.5)
    ins.spines["top"].set_visible(False)
    ins.spines["right"].set_visible(False)
    ins.legend(loc="lower right", fontsize=6.4, handlelength=1.4, borderpad=0.2)

    # ---- Panel (b): Secant stiffness degradation vs Karsan-Jirsa & Mander ----
    xs = np.linspace(0.08, 10.0, 180)
    esu_mr, esrc_mr, esu_kj, esu_man = [], [], [], []
    for v in xs:
        e = v * ec
        fun_v = float(popovics_mag(c, e))
        ops.wipe()
        ops.uniaxialMaterial("Concrete04", 1, -fc, -ec, -1.0, Ec, 0.0, 0.0, 0.1, *RULE)
        ops.testUniaxialMaterial(1)
        ops.setStrain(-e)
        s1 = -ops.getStress()
        pl_mr = measure_epl_mag(c, e)
        ops.wipe()
        ops.uniaxialMaterial("Concrete04", 1, -fc, -ec, -1.0, Ec, 0.0, 0.0, 0.1, *RULE)
        ops.testUniaxialMaterial(1)
        ops.setStrain(-e)
        ops.setStrain(-pl_mr)
        ops.setStrain(-e)
        s2 = -ops.getStress()
        esu_mr.append(s1 / (e - pl_mr) / Ec)
        esrc_mr.append(s2 / (e - pl_mr) / Ec)

        ops.wipe()
        ops.uniaxialMaterial("Concrete04", 1, -fc, -ec, -1.0, Ec)
        ops.testUniaxialMaterial(1)
        ops.setStrain(-e)
        ops.setStrain(-e * 0.999)
        esu_kj.append(ops.getTangent() / Ec)

        pl_man = mander_epl_mag(c, e)
        esu_man.append(fun_v / (e - pl_man) / Ec)

    ax_b.axvline(2.5, color="#888888", ls="--", lw=0.85, zorder=1)
    ax_b.text(2.62, 0.99, r"$2.5\,\varepsilon_c$", fontsize=7.8, color="#555555", va="top")
    ax_b.plot(xs, esu_kj, color=VERMILION, ls="--", lw=1.25, label="KarsanJirsa (default)", zorder=2)
    ax_b.plot(xs, esu_man, color=SLATE, ls="-.", lw=1.15, label="Mander (1988)", zorder=2)
    ax_b.plot(xs, esu_mr, color=BLUE, lw=1.6, label=r"MartinezRueda $E_{su}/E_c$", zorder=3)
    ax_b.plot(xs, esrc_mr, color=TEAL, lw=1.4, label=r"MartinezRueda $E_{src}/E_c$", zorder=3)

    ax_b.annotate(
        "Mander stiffness\nrebound",
        xy=(6.6, esu_man[np.argmin(np.abs(xs - 6.6))]),
        xytext=(5.7, 0.39),
        fontsize=7.4,
        color=SLATE,
        ha="center",
        arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=0.8),
    )
    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(0.0, 1.08)
    label_axes(
        ax_b,
        "(b) Secant stiffness degradation",
        r"$|\varepsilon_{un}| / |\varepsilon_c|$",
        r"Secant stiffness / $E_c$",
    )
    ax_b.legend(loc="upper right", fontsize=7.4)

    # ---- Panel (c): Hysteretic energy per stabilized cycle ----
    xe = np.linspace(0.08, 3.5, 90)
    w_unc, w_con = [], []
    for v in xe:
        for cc, acc in ((UNCONFINED, w_unc), (CONFINED, w_con)):
            eun_v = v * cc[1]
            pl_v = measure_epl_mag(cc, eun_v)
            fnew_v = float(popovics_mag(cc, eun_v, scale=0.9))
            acc.append(fnew_v * (eun_v - pl_v) / 6.0 * 1e3)  # kJ/m^3

    ax_c.plot(xe, np.zeros_like(xe), color=VERMILION, ls="--", lw=1.35, label="KarsanJirsa (both = 0)", zorder=2)
    ax_c.plot(xe, w_con, color=BLUE, lw=1.65, label="Confined (MartinezRueda)", zorder=3)
    ax_c.plot(xe, w_unc, color=TEAL, lw=1.6, label="Unconfined (MartinezRueda)", zorder=3)

    ax_c.text(
        2.28,
        13.5,
        r"$W_{\mathrm{loop}} = \frac{1}{6}\,f_{new}\,(\varepsilon_{un}-\varepsilon_{pl})$",
        fontsize=7.7,
        color="#333333",
        ha="center",
        bbox=dict(boxstyle="round,pad=0.28", fc="#F7F7F7", ec="#CCCCCC", lw=0.7),
    )

    ymax_c = math.ceil(max(w_con) * 1.16 / 5.0) * 5.0
    ax_c.set_xlim(0.0, 3.5)
    ax_c.set_ylim(-1.2, ymax_c)
    label_axes(
        ax_c,
        "(c) Energy per stabilized cycle",
        r"Cycle amplitude $|\varepsilon_{un}| / |\varepsilon_c|$",
        r"Dissipated energy ($\mathrm{kJ/m^3}$)",
    )
    ax_c.legend(loc="upper left", fontsize=7.4)

    save_svg(fig, "cyclic_inelastic_stiffness.svg")


# ---------------------------------------------------------------------------
# Figure 4: cyclic_tension.svg — Brittle vs Softening & Post-compression
# ---------------------------------------------------------------------------
def make_cyclic_tension():
    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(8.8, 3.75), layout="constrained")
    fc, ec, ecu, Ec = CONFINED
    fct = 2.2
    et_crack = fct / Ec

    # ---- Panel (a): Tension without prior compression ----
    zero_axes(ax_a, horiz=True, vert=True)
    x_soft = path([0.0002, 0.0, 0.0005, 0.0, 0.0012], n=300)
    s_soft = response(CONFINED, x_soft, fct=fct, et=0.001, beta=0.1)
    # Include exact cracking strain in brittle path so peak hits exact fct
    x_brit = np.concatenate([
        np.linspace(0.0, et_crack, 60),
        np.array([et_crack * (1.0 + 1e-6)]),
        np.linspace(et_crack * 1.001, 0.0012, 120),
    ])
    s_brit = response(CONFINED, x_brit, fct=fct, et=0.0, beta=0.1)

    ax_a.plot(
        x_soft * 1e3, s_soft, color=BLUE, lw=1.6,
        label=r"$e_t = 0.001,\ \beta = 0.1$ (softening)", zorder=3,
    )
    ax_a.plot(
        x_brit * 1e3, s_brit, color=VERMILION, ls="--", lw=1.45,
        label=r"$e_t \leq f_{ct}/E_c$ (brittle, paper)", zorder=3.5,
    )

    dot(ax_a, et_crack * 1e3, fct, r"$f_{ct}$", 8, 2, ha="left", fontsize=8.5)
    dot(ax_a, 1.0, 0.1 * fct, r"$\beta f_{ct}$ at $e_t$", -2, 19, ha="center", arrow=True, fontsize=8.2)

    ax_a.set_xlim(-0.04, 1.24)
    ax_a.set_ylim(-0.15, 2.55)
    label_axes(ax_a, r"(a) Tension without prior compression ($f_{ct} = 2.2\ \mathrm{MPa}$)")
    ax_a.legend(loc="upper right", fontsize=8.0)

    # ---- Panel (b): Tension after prior compression ----
    zero_axes(ax_b, horiz=True, vert=True)
    ymin, ymax = -6.0, 3.0
    ax_b.axhspan(0.0, ymax, facecolor="#F5F9FE", edgecolor="none", zorder=0)

    for r_fac, color in ((0.3, BLUE), (0.8, VERMILION), (1.5, TEAL)):
        e_peak = -r_fac * ec
        epl_pos = measure_epl_mag(CONFINED, r_fac * ec)
        epl = -epl_pos
        e_crack = epl + et_crack
        # Construct path hitting exact epl and exact cracking strain epl + fct/Ec
        seg_comp = np.linspace(0.0, e_peak, 200)
        seg_un = np.linspace(e_peak, epl, 600)[1:]
        seg_ten = np.concatenate([
            np.linspace(epl, e_crack, 60)[1:],
            np.array([e_crack + 1e-8]),
            np.linspace(e_crack + 1e-6, 0.0, 80),
        ])
        x_t = np.concatenate([seg_comp, seg_un, seg_ten])
        s_t = response(CONFINED, x_t, fct=fct, et=0.0, beta=0.1)
        x_u = x_t[len(seg_comp):] * 1e3
        s_u = s_t[len(seg_comp):]

        keep = s_u >= ymin - 0.05
        ax_b.plot(
            x_u[keep],
            np.maximum(s_u[keep], ymin),
            color=color,
            lw=1.6,
            solid_joinstyle="bevel",
            label=rf"${r_fac:g}\,\varepsilon_{{cc}}$",
            zorder=3,
        )
        # Mark exact analytical reduced tensile strength peak
        f_red = fct * max(0.0, 1.0 - epl_pos / ec)
        ax_b.plot(
            [e_crack * 1e3], [f_red], "o",
            ms=4.3, mfc="#FFFFFF", mec=color, mew=1.4, zorder=6,
        )

    ax_b.text(
        -5.90,
        2.45,
        r"$f_{t,\mathrm{red}} = f_{ct}\,(1 - \varepsilon_{pl}/\varepsilon_{cc})$"
        "\n(vanishes for " + r"$\varepsilon_{pl} \geq \varepsilon_{cc}$)",
        fontsize=7.9,
        color="#333333",
        ha="left",
        va="top",
        bbox=dict(boxstyle="round,pad=0.3", fc="#FFFFFF", ec="#CCCCCC", lw=0.7),
    )

    ax_b.set_xlim(-6.2, 0.25)
    ax_b.set_ylim(ymin, ymax)
    label_axes(ax_b, r"(b) Tension after compression ($e_t = 0$)")
    ax_b.legend(
        title="unloaded from", title_fontsize=8.0, fontsize=8.0,
        loc="lower center", bbox_to_anchor=(-3.75, ymin), bbox_transform=ax_b.transData,
    )

    save_svg(fig, "cyclic_tension.svg")


# ---------------------------------------------------------------------------
# Figure 5: cyclic_white_noise.svg — OpenSees Digital benchmark (M. H. Scott)
# ---------------------------------------------------------------------------
def make_white_noise():
    """Strain histories of OpenSees Digital for the two concretes of the
    comparison with SeismoStruct. The largest strain is 3 eps_c; for the
    unconfined concrete this is 4 eps_y = 0.006, as in OpenSees Digital."""
    peaks = [
        s * v * 0.75
        for v in (0.5, 0.5, 1, 1, 1.5, 1.5, 2, 2, 3, 3, 4, 4) for s in (1, -1)
    ] + [0.0]
    rng = random.Random(298650)
    raw = [
        NormalDist().inv_cdf(rng.random()) * min(1.0, i / 50.0, (200 - i) / 50.0)
        for i in range(1, 201)
    ]
    top = max(abs(v) for v in raw)
    noise = [3.0 * v / top for v in raw]

    fig, axes = plt.subplots(
        3, 2, figsize=(8.8, 8.0), layout="constrained", height_ratios=(0.62, 1.5, 1.5)
    )
    histories = (
        (peaks, "(a) Increasing amplitudes", "Half-cycle", 400),
        (noise, "(b) White noise (seed 298650, 200 pulses)", "Pulse", 200),
    )
    concretes = (
        (SS_UNCONFINED, "Unconfined", r"f'_c", r"\varepsilon_c", "cd", (-6.2, 0.3), (-30.5, 3.6)),
        (SS_CONFINED, "Confined", r"f'_{cc}", r"\varepsilon_{cc}", "ef", (-12.4, 0.6), (-36.5, 4.2)),
    )

    for j, (targets, title, xlab, n) in enumerate(histories):
        ax = axes[0, j]
        zero_axes(ax, horiz=True, vert=False)
        ax.plot(range(len(targets) + 1), [0.0] + targets, color=CHARCOAL, lw=0.95)
        ax.set_xlim(0, len(targets))
        ax.set_ylim(-3.3, 3.3)
        ax.set_yticks([-3, 0, 3])
        label_axes(ax, title, xlab, r"Strain / $|\varepsilon_c|$")

        for i, (c, name, f_sym, e_sym, letters, xlim, ylim) in enumerate(concretes, 1):
            ax = axes[i, j]
            e = path(targets, n=n) * c[1]
            e_env = np.linspace(0.0, -xlim[0] / 1e3, 300)
            zero_axes(ax, horiz=True, vert=True)
            ax.plot(
                -e_env * 1e3, -popovics_mag(c, e_env), color=SLATE, ls="--", lw=0.95,
                label="Popovics envelope", zorder=1.5,
            )
            ax.plot(
                e * 1e3, once(e, response(c, e, fct=SS_FCT, rule=())), color=VERMILION,
                ls="--", lw=1.1, label="KarsanJirsa (default)", zorder=2.5,
            )
            ax.plot(
                e * 1e3, response(c, e, fct=SS_FCT, rule=RULE), color=BLUE, lw=1.2,
                label="MartinezRueda", zorder=3.5,
            )
            ax.set_xlim(*xlim)
            ax.set_ylim(*ylim)
            label_axes(
                ax,
                rf"({letters[j]}) {name} (${f_sym} = -{c[0]:.1f}\ \mathrm{{MPa}},\ "
                rf"{e_sym} = -{c[1] * 1e3:.1f}$‰)",
            )

    handles, labels = axes[1, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside lower center", ncols=3, columnspacing=1.6)
    save_svg(fig, "cyclic_white_noise.svg")


# ---------------------------------------------------------------------------
# Figure 6: cyclic_seismostruct.svg — OpenSees Concrete04 vs SeismoStruct con_ma
# ---------------------------------------------------------------------------
def make_seismostruct_comparison():
    xlsx = (
        r"C:\Github\Concrete04_MartinezRueda_prikazi"
        r"\usporedba_seismostruct\SeismoStruct_Data.xlsx"
    )
    if not os.path.isfile(xlsx):
        print("Skipping cyclic_seismostruct.svg (SeismoStruct_Data.xlsx not found)")
        return

    wb = openpyxl.load_workbook(xlsx, data_only=True)
    cases = [
        (
            "Unconfined",
            SS_UNCONFINED,
            SS_FCT,
            r"(a) Unconfined ($f'_c = -28.0\ \mathrm{MPa},\ \varepsilon_c = -2.0$‰)",
            (-30.5, 3.6),
            (871, "partial\nunload.", (-4.4, -27.2)),
            (196, None),
        ),
        (
            "Confined",
            SS_CONFINED,
            SS_FCT,
            r"(b) Confined ($k = 1.2$: $f'_{cc} = -33.6\ \mathrm{MPa},\ \varepsilon_{cc} = -4.0$‰)",
            (-36.5, 4.2),
            (1300, "partial\nunload.", (-6.8, -22.0)),
            (196, "tension\nramp"),
        ),
    ]

    fig, axes = plt.subplots(
        2, 2, figsize=(9.2, 5.25), layout="constrained", height_ratios=(1.75, 0.78)
    )

    for j, (sheet, c, ft, title, ylim, callout_top, callout_bot) in enumerate(cases):
        ws = wb[sheet]
        e = np.array([ws.cell(r, 2).value for r in range(2, ws.max_row + 1)], dtype=float)
        s_ss = np.array([ws.cell(r, 3).value for r in range(2, ws.max_row + 1)], dtype=float)
        s_ops = response(c, e, fct=ft, et=0.0, beta=0.1, rule=RULE)
        diff = s_ops - s_ss
        rms = float(np.sqrt(np.mean(diff ** 2)))
        fc = c[0]

        ax_top, ax_bot = axes[0, j], axes[1, j]

        # ---- Top: Stress-strain comparison ----
        zero_axes(ax_top, horiz=True, vert=True)
        e_env = np.linspace(0.0, abs(e.min()) * 1.03, 350)
        ax_top.plot(
            -e_env * 1e3,
            -popovics_mag(c, e_env),
            color=SLATE,
            ls="--",
            lw=0.95,
            label="Popovics envelope",
            zorder=1.2,
        )
        ax_top.plot(
            e * 1e3,
            s_ss,
            color=VERMILION,
            lw=2.15,
            solid_joinstyle="bevel",
            label="SeismoStruct (con_ma)",
            zorder=2.5,
        )
        ax_top.plot(
            e * 1e3,
            s_ops,
            color=BLUE,
            lw=1.25,
            solid_joinstyle="bevel",
            label="OpenSees (Concrete04 -cyclic MartinezRueda)",
            zorder=3.5,
        )

        # Compact quantitative summary badge
        ax_top.text(
            -9.15,
            ylim[0] + 1.3,
            f"RMS = {rms:.2f} MPa ({100.0 * rms / fc:.1f}% $f'_c$)"
            if j == 0
            else f"RMS = {rms:.2f} MPa ({100.0 * rms / fc:.1f}% $f'_{{cc}}$)",
            fontsize=7.9,
            color="#222222",
            ha="left",
            va="bottom",
            bbox=dict(boxstyle="round,pad=0.28", fc="#FFFFFF", ec="#CCCCCC", lw=0.7),
            zorder=6,
        )

        ax_top.set_xlim(-9.4, 0.85)
        ax_top.set_ylim(*ylim)
        label_axes(ax_top, title, "Strain (‰)", "Stress (MPa)")

        # ---- Bottom: Step-by-step stress residual ----
        steps = np.arange(len(e))
        zero_axes(ax_bot, horiz=True, vert=False)
        ax_bot.fill_between(steps, 0.0, diff, facecolor=BLUE_TINT, edgecolor="none", zorder=1.5)
        ax_bot.plot(steps, diff, color=BLUE, lw=1.05, zorder=3)

        # Label key localized residual events clearly
        if j == 0:
            ax_bot.annotate(
                "tension\nramp",
                xy=(384, diff[384]),
                xytext=(210, -2.00),
                fontsize=7.2,
                color="#444444",
                ha="center",
                va="center",
                arrowprops=dict(arrowstyle="-", color="#777777", lw=0.7),
            )
            ax_bot.annotate(
                "return branch",
                xy=(686, diff[686]),
                xytext=(686, 0.80),
                fontsize=7.2,
                color="#444444",
                ha="center",
                va="center",
                arrowprops=dict(arrowstyle="-", color="#777777", lw=0.7),
            )
            ax_bot.annotate(
                "partial unloading",
                xy=(871, diff[871]),
                xytext=(1085, -2.20),
                fontsize=7.2,
                color="#444444",
                ha="center",
                va="center",
                arrowprops=dict(arrowstyle="-", color="#777777", lw=0.7),
            )
        else:
            ax_bot.annotate(
                "tension\nramp",
                xy=(196, diff[196]),
                xytext=(380, -2.05),
                fontsize=7.2,
                color="#444444",
                ha="center",
                va="center",
                arrowprops=dict(arrowstyle="-", color="#777777", lw=0.7),
            )
            ax_bot.annotate(
                "return branch",
                xy=(686, diff[686]),
                xytext=(686, 0.80),
                fontsize=7.2,
                color="#444444",
                ha="center",
                va="center",
                arrowprops=dict(arrowstyle="-", color="#777777", lw=0.7),
            )
            ax_bot.annotate(
                "partial unloading",
                xy=(1300, diff[1300]),
                xytext=(1045, -2.20),
                fontsize=7.2,
                color="#444444",
                ha="center",
                va="center",
                arrowprops=dict(arrowstyle="-", color="#777777", lw=0.7),
            )

        ax_bot.set_xlim(0, len(e) - 1)
        ax_bot.set_ylim(-2.8, 1.4)
        ax_bot.set_yticks([-2.0, -1.0, 0.0, 1.0])
        label_axes(
            ax_bot,
            "",
            "Loading step",
            r"$\sigma_{\mathrm{OPS}} - \sigma_{\mathrm{SS}}$ (MPa)",
        )

    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside lower center", ncols=3, columnspacing=1.5)
    save_svg(fig, "cyclic_seismostruct.svg")


if __name__ == "__main__":
    make_cyclic_response()
    make_cyclic_rules()
    make_inelastic_and_stiffness()
    make_cyclic_tension()
    make_white_noise()
    make_seismostruct_comparison()
