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


# ---------------------------------------------------------------- estilo de revista (Cap. 5 en adelante)
ANCHO = 5.93            # ancho del texto de la tesis en pulgadas, para que las letras salgan a tamano real
AZo, ROo = '#1f4e9e', '#b8322a'    # bordes y lineas
AZr, ROr = '#dbe6f6', '#f9dedb'    # rellenos
G, G2 = 0.8, 0.5        # solo dos grosores: G para ejes y datos, G2 para marcas menores, cotas y grilla


def revista():
    """Ejes al modo de MATLAB: caja cerrada, marcas menores hacia adentro, grilla fina punteada, leyenda recta."""
    plt.rcParams.update({
        'font.size': 9.5, 'axes.labelsize': 10, 'xtick.labelsize': 9.5, 'ytick.labelsize': 9.5, 'axes.titlesize': 10,
        'axes.linewidth': G, 'lines.linewidth': G, 'grid.color': '0.72', 'grid.linewidth': G2, 'grid.linestyle': (0, (1, 2)),
        'xtick.major.size': 4.5, 'ytick.major.size': 4.5, 'xtick.minor.size': 2.3, 'ytick.minor.size': 2.3,
        'xtick.major.width': G, 'ytick.major.width': G, 'xtick.minor.width': G2, 'ytick.minor.width': G2, 'lines.solid_joinstyle': 'miter',
        'legend.fontsize': 9, 'legend.edgecolor': 'k', 'legend.framealpha': 1, 'legend.borderpad': 0.35,
        'legend.handlelength': 1.7, 'legend.columnspacing': 1.3, 'legend.handletextpad': 0.5,
        'patch.linewidth': G, 'savefig.bbox': None})


def ejes(alto, izq=0.62, der=0.13, aba=0.46, arr=0.34):
    """Un eje con margenes fijos en pulgadas, para que todas las figuras queden alineadas entre si."""
    fig = plt.figure(figsize=(ANCHO, alto))
    ax = fig.add_axes([izq / ANCHO, aba / alto, (ANCHO - izq - der) / ANCHO, (alto - aba - arr) / alto])
    return fig, ax


def leyenda(ax, *a, ncol=4, **kw):
    """Leyenda sobre el eje, alineada a su borde derecho."""
    l = ax.legend(*a, ncol=ncol, loc='lower right', bbox_to_anchor=(1.0, 1.035), borderaxespad=0, **kw)
    l.get_frame().set_linewidth(G); return l
