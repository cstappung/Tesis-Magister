import glob
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.path import Path
from matplotlib.patches import PathPatch, FancyBboxPatch, Polygon
import matplotlib.patheffects as pe

for f in glob.glob('/usr/share/texmf/fonts/opentype/public/lm/lmroman10-*.otf'):
    fm.fontManager.addfont(f)
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['Latin Modern Roman'],
                     'mathtext.fontset': 'cm', 'font.size': 10, 'axes.unicode_minus': True,
                     'savefig.bbox': 'tight', 'savefig.pad_inches': 0.03})
AZ, RO = '#1f4fbf', '#c62828'
AZc, ROc = '#e8eefb', '#fbeaea'
PI = np.pi
OUT = './'

up = [0.60, 1.00, 2.30]          # alpha_1..alpha_3 (ascensos)
dn = [0.35, 1.90, 2.75]          # alpha_4..alpha_6 (descensos)
d = 3

fig, ax = plt.subplots(figsize=(6.3, 3.55))
ax.set_xlim(-0.55, 2 * PI + 0.25)
ax.set_ylim(-0.95, 4.05)
ax.axis('off')

# ------------------------------------------------------------ patron real
Y0, H = 3.38, 0.42                 # nivel 0 y escala
yl = lambda u: Y0 + H * u
for u in (-1, 0, 1):
    ax.plot([0, PI], [yl(u)] * 2, color='0.88', lw=0.6, zorder=1)
    ax.text(-0.08, yl(u), {-1: '$-1$', 0: '$0$', 1: '$+1$'}[u], ha='right', va='center', fontsize=9)
ax.text(-0.42, Y0, '$u$', ha='center', va='center', fontsize=10)
tr = sorted([(a, 1) for a in up] + [(a, -1) for a in dn])
xs, ys, u = [0], [yl(0)], 0
for a, du in tr:
    xs += [a, a]; ys += [yl(u), yl(u + du)]; u += du
xs.append(PI); ys.append(yl(u))
ax.plot(xs, ys, color='k', lw=1.7, zorder=4, solid_joinstyle='miter')
u = 0
for a, du in tr:
    ax.plot([a, a], [yl(u), yl(u + du)], color=AZ if du > 0 else RO, lw=1.9, zorder=5, solid_capstyle='butt')
    u += du

# eje alfa
YA = 2.25
ax.annotate('', xy=(PI + 0.18, YA), xytext=(0, YA),
            arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k', mutation_scale=9))
for x, t in ((0, '$0$'), (PI / 2, r'$\pi/2$'), (PI, r'$\pi$')):
    ax.plot([x, x], [YA - 0.06, YA + 0.06], color='k', lw=0.9)
    ax.text(x, YA + 0.13, t, ha='center', va='bottom', fontsize=8.5, color='0.25')
ax.text(PI + 0.24, YA, r'$\alpha$', ha='left', va='center', fontsize=11)
# guias del patron al eje y marcadores
for i, a in enumerate(up):
    ax.plot([a, a], [YA, yl(-1) - 0.05], color=AZ, lw=0.6, ls=(0, (1.5, 1.5)), zorder=2)
    ax.plot(a, YA, marker='o', color=AZ, ms=5, zorder=6)
for i, a in enumerate(dn):
    ax.plot([a, a], [YA, yl(-1) - 0.05], color=RO, lw=0.6, ls=(0, (1.5, 1.5)), zorder=2)
    ax.plot(a, YA, marker='o', color=RO, ms=5, zorder=6)

# ------------------------------------------------------------ eje gamma
YG = 0.0
ax.add_patch(FancyBboxPatch((0, YG - 0.75), PI, 0.75, boxstyle='square,pad=0', fc=AZc, ec='none', zorder=0))
ax.add_patch(FancyBboxPatch((PI, YG - 0.75), PI, 0.75, boxstyle='square,pad=0', fc=ROc, ec='none', zorder=0))
ax.annotate('', xy=(2 * PI + 0.18, YG), xytext=(0, YG),
            arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k', mutation_scale=9))
ax.text(2 * PI + 0.24, YG, r'$\gamma$', ha='left', va='center', fontsize=11)
for x, t in ((0, '$0$'), (PI / 2, r'$\pi/2$'), (PI, r'$\pi$'), (3 * PI / 2, r'$3\pi/2$'), (2 * PI, r'$2\pi$')):
    ax.plot([x, x], [YG - 0.06, YG + 0.06], color='k', lw=0.9)
    ax.text(x, YG - 0.12, t, ha='center', va='top', fontsize=8.5, color='0.25')
ax.text(PI / 2, YG - 0.6, r'ascensos, $\gamma_i=\alpha_i$', ha='center', va='center', color=AZ, fontsize=9.5)
ax.text(1.5 * PI, YG - 0.6, r'descensos, $\gamma_i=\alpha_i+\pi$', ha='center', va='center', color=RO, fontsize=9.5)


def ruta(pts, r=0.13):
    """Polilinea con esquinas redondeadas."""
    v, c = [pts[0]], [Path.MOVETO]
    for k in range(1, len(pts) - 1):
        p0, p1, p2 = map(np.array, (pts[k - 1], pts[k], pts[k + 1]))
        a = p1 + (p0 - p1) / np.linalg.norm(p0 - p1) * r
        b = p1 + (p2 - p1) / np.linalg.norm(p2 - p1) * r
        v += [tuple(a), tuple(p1), tuple(b)]; c += [Path.LINETO, Path.CURVE3, Path.CURVE3]
    v.append(pts[-1]); c.append(Path.LINETO)
    return Path(v, c)


def punta(x, y, col):
    w, h = 0.07, 0.16
    ax.add_patch(Polygon([(x - w, y + h), (x + w, y + h), (x, y)], closed=True, fc=col, ec=col, zorder=5))


YT = YG + 0.14                     # llegada (deja espacio a la punta)
# carriles de los descensos: el primero va mas abajo para que no se crucen
lanes = [0.62, 1.02, 1.42]
for k, a in enumerate(dn):
    yk = lanes[k]
    p = ruta([(a, YA - 0.12), (a, yk), (a + PI, yk), (a + PI, YT + 0.16)])
    ax.add_patch(PathPatch(p, fc='none', ec=RO, lw=1.15, zorder=3, capstyle='butt'))
    punta(a + PI, YT, RO)
    xm = a + PI / 2
    ax.text(xm, yk + 0.04, r'$+\pi$', ha='center', va='bottom', fontsize=8.5, color=RO,
            path_effects=[pe.withStroke(linewidth=2.5, foreground='white')], zorder=4)
# ascensos: verticales, con halo blanco para "saltar" los carriles
for a in up:
    ax.plot([a, a], [YA - 0.12, YT + 0.16], color=AZ, lw=1.15, zorder=4,
            path_effects=[pe.Stroke(linewidth=4.5, foreground='white'), pe.Normal()])
    punta(a, YT, AZ)
# marcadores y nombres en el eje gamma
for i, a in enumerate(up):
    ax.plot(a, YG, marker='o', color=AZ, ms=5, zorder=6)
for i, a in enumerate(dn):
    ax.plot(a + PI, YG, marker='o', color=RO, ms=5, zorder=6)
# nombres alfa_i = gamma_i: junto al eje alfa
for i, a in enumerate(up):
    ax.text(a + 0.05, YA - 0.08, r'$\alpha_%d$' % (i + 1), ha='left', va='top', fontsize=9, color=AZ,
            path_effects=[pe.withStroke(linewidth=2.5, foreground='white')], zorder=7)
for i, a in enumerate(dn):
    ax.text(a + 0.05, YA - 0.08, r'$\alpha_%d$' % (i + d + 1), ha='left', va='top', fontsize=9, color=RO,
            path_effects=[pe.withStroke(linewidth=2.5, foreground='white')], zorder=7)
for i, a in enumerate(up):
    ax.text(a + 0.05, YG + 0.07, r'$\gamma_%d$' % (i + 1), ha='left', va='bottom', fontsize=9, color=AZ,
            path_effects=[pe.withStroke(linewidth=2.5, foreground='white')], zorder=7)
for i, a in enumerate(dn):
    ax.text(a + PI + 0.05, YG + 0.07, r'$\gamma_%d$' % (i + d + 1), ha='left', va='bottom', fontsize=9,
            color=RO, path_effects=[pe.withStroke(linewidth=2.5, foreground='white')], zorder=7)

# ------------------------------------------------------------ recuadro con la regla
bx, by = 3.82, 2.3
ax.add_patch(FancyBboxPatch((bx, by), 2.4, 1.6, boxstyle='round,pad=0.04,rounding_size=0.08',
                            fc='white', ec='0.55', lw=0.7, zorder=2))
ax.text(bx + 1.2, by + 1.18, r'$\gamma_i=\alpha_i+\dfrac{1-\Delta u_i}{2}\,\pi$', ha='center', va='center',
        fontsize=11.5)
ax.plot([bx + 0.13, bx + 0.25], [by + 0.62] * 2, color=AZ, lw=2.2)
ax.text(bx + 0.34, by + 0.62, r'$\Delta u_i=+1\ \Rightarrow\ \gamma_i=\alpha_i$', ha='left', va='center', fontsize=9.5)
ax.plot([bx + 0.13, bx + 0.25], [by + 0.27] * 2, color=RO, lw=2.2)
ax.text(bx + 0.34, by + 0.27, r'$\Delta u_i=-1\ \Rightarrow\ \gamma_i=\alpha_i+\pi$', ha='left', va='center', fontsize=9.5)

fig.savefig(OUT + 'fig_angulo_virtual.pdf')
fig.savefig(OUT + 'fig_angulo_virtual.png', dpi=130)
print('ok')
