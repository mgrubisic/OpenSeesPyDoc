"""Figure examples.svg: results of mcft_panel.py and mcft_column.py."""
import matplotlib.pyplot as plt

from mcft_column import pushover
from mcft_panel import panel

plt.rcParams.update({'font.size': 9, 'svg.hashsalt': 'mcft', 'axes.spines.top': False, 'axes.spines.right': False, 'savefig.facecolor': 'white'})
f, (a, c) = plt.subplots(1, 2, figsize=(8.0, 3.4), layout='constrained')
g, v, _ = panel()
a.plot([1e3*x for x in g], v, color='#1c4f8f', lw=1.8)
a.axhline(4.55, color='#6b6a66', lw=0.9, ls='--')
a.axhline(4.26, color='#d9541e', lw=0.9, ls='-.')
a.text(0.1, 4.62, 'strength, Table 2 of the 1986 paper', color='#6b6a66', va='bottom', fontsize=8)
a.text(0.1, 4.19, 'test', color='#d9541e', va='top', fontsize=8)
a.set(title='(a) Panel PV20', xlabel='Shear strain [10$^{-3}$]', ylabel='Shear stress [MPa]', xlim=(0, 9.5), ylim=(0, 5.2))
for spacing, color in ((250.0, '#d9541e'), (100.0, '#1c4f8f')):
    for with_dowel, ls in ((False, '-'), (True, '--')):
        u, V, _, ok = pushover(spacing, with_dowel)
        assert ok
        c.plot(u, V, color=color, ls=ls, lw=1.8, label=f"stirrups at {spacing:.0f} mm{', with dowel action' if with_dowel else ''}")
c.set(title='(b) Column', xlabel='Lateral displacement at the top [mm]', ylabel='Shear force [kN]', xlim=(0, 24), ylim=(0, 480))
c.legend(frameon=False, fontsize=8, loc='lower right')
f.savefig('examples.svg', metadata={'Date': None})
f.savefig('examples_check.png', dpi=110)
