"""Estilo comun de las figuras en matplotlib."""
import glob
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

for f in glob.glob('/usr/share/texmf/fonts/opentype/public/lm/lmroman10-*.otf'):
    fm.fontManager.addfont(f)
plt.rcParams.update({
    'font.family': 'serif', 'font.serif': ['Latin Modern Roman'], 'mathtext.fontset': 'cm',
    'font.size': 10, 'axes.unicode_minus': True,
    'axes.linewidth': 0.8, 'axes.grid': True, 'grid.color': '0.87', 'grid.linewidth': 0.6, 'axes.axisbelow': True,
    'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
    'legend.frameon': True, 'legend.edgecolor': '0.3', 'legend.fancybox': False,
    'savefig.bbox': 'tight', 'savefig.pad_inches': 0.03})
AZ, RO = '#1f4fbf', '#c62828'
AZc, ROc = '#c9d6f2', '#efb9b9'
PI = np.pi


def guardar(fig, nombre):
    fig.savefig(nombre + '.pdf'); fig.savefig(nombre + '.png', dpi=130); plt.close(fig)


def letra(ax, t, x=0.012, y=0.93):
    ax.text(x, y, t, transform=ax.transAxes, ha='left', va='top', fontsize=10, zorder=9,
            bbox=dict(fc='white', ec='none', pad=1))


def nivel(tr, x):
    u = np.zeros_like(x)
    for a, du in tr:
        u += du * (x >= a)
    return u


def escalon(ax, tr, x1=PI, **kw):
    xs, ys, u = [0], [0], 0
    for a, du in tr:
        xs += [a, a]; ys += [u, u + du]; u += du
    xs.append(x1); ys.append(u)
    ax.plot(xs, ys, **kw)
