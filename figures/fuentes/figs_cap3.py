import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import glob
from matplotlib import font_manager as fm
for f in glob.glob('/usr/share/texmf/fonts/opentype/public/lm/lmroman10-*.otf'):
    fm.fontManager.addfont(f)
from matplotlib.patches import FancyArrowPatch

plt.rcParams.update({
    'font.family': 'serif', 'font.serif': ['Latin Modern Roman'], 'mathtext.fontset': 'cm',
    'font.size': 10, 'axes.unicode_minus': True,
    'axes.linewidth': 0.8, 'axes.grid': True,
    'grid.color': '0.85', 'grid.linewidth': 0.6,
    'xtick.direction': 'in', 'ytick.direction': 'in',
    'xtick.top': True, 'ytick.right': True,
    'xtick.major.size': 4, 'ytick.major.size': 4,
    'legend.frameon': True, 'legend.edgecolor': '0.3', 'legend.fancybox': False,
    'savefig.bbox': 'tight', 'savefig.pad_inches': 0.02,
})
AZ, RO, NE = (0, 0.25, 0.85), (0.85, 0.1, 0.1), 'k'
OUT = './'
PI = np.pi
TICKS = [0, PI/4, PI/2, 3*PI/4, PI]
TL = ['$0$', r'$\pi/4$', r'$\pi/2$', r'$3\pi/4$', r'$\pi$']


def escalon(ax, tr, x0=0, x1=PI, u0=0, **kw):
    """tr: lista de (angulo, delta) ordenada."""
    xs, us, u = [x0], [u0], u0
    for a, du in tr:
        xs += [a, a]; us += [u, u + du]; u += du
    xs.append(x1); us.append(u)
    ax.plot(xs, us, **kw)
    return u


# ---------------------------------------------------------------- patron d=5
g_up = [0.394, 0.508, 1.091, 2.411, 3.028]
g_dn = [0.274, 0.772, 2.113, 2.708, 2.894]
tr = sorted([(a, 1) for a in g_up] + [(a, -1) for a in g_dn])
fig, ax = plt.subplots(figsize=(6.3, 2.5))
escalon(ax, tr, color=NE, lw=2.0, zorder=3)
u = 0
for a, du in tr:
    c = AZ if du > 0 else RO
    ax.plot([a, a], [u, u + du], color=c, lw=2.0, zorder=4)
    ext = u if abs(u) > abs(u + du) else u + du
    u += du
    ax.plot(a, ext, 'o', color=c, ms=5, zorder=5)
lab_up = [r'$\gamma_%d$' % (i + 1) for i in range(5)]
lab_dn = [r'$\gamma_{%d+d}-\pi$' % (i + 1) for i in range(5)]
u = 0
for a, du in tr:
    ext = u if abs(u) > abs(u + du) else u + du
    u += du
    if du > 0:
        txt, c = lab_up[g_up.index(a)], AZ
    else:
        txt, c = lab_dn[g_dn.index(a)], RO
    ha = 'right' if du < 0 else 'left'
    if ext > 0:
        ha = 'center'
    off = {'right': -0.03, 'left': 0.03, 'center': 0}[ha]
    ax.text(a + off, ext + (0.12 if ext > 0 else -0.14), txt,
            color=c, ha=ha, va='bottom' if ext > 0 else 'top', fontsize=10)
ax.set_xlim(0, PI); ax.set_ylim(-1.6, 1.6)
ax.set_xticks(TICKS, TL); ax.set_yticks([-1, 0, 1], ['$-1$', '$0$', '$1$'])
ax.set_xlabel(r'Ángulo $\theta$ [rad]'); ax.set_ylabel(r'Nivel $u$')
fig.savefig(OUT + 'fig_patron_d5.pdf'); fig.savefig(OUT + 'fig_patron_d5.png', dpi=110)
plt.close(fig)

# ------------------------------------------------------------- angulo virtual
up = [0.60, 1.00, 2.30]
dn = [0.35, 1.90, 2.75]
d = 3
tr1 = sorted([(a, 1) for a in up] + [(a, -1) for a in dn])
tr2 = sorted([(a + PI, -1) for a in up] + [(a + PI, 1) for a in dn])
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.3, 3.3), sharex=True,
                             gridspec_kw=dict(height_ratios=[2.2, 1], hspace=0.08))
a1.axvspan(PI, 2 * PI, color='0.94', zorder=0, lw=0)
escalon(a1, tr1 + tr2, x0=0, x1=2 * PI, color=NE, lw=1.8, zorder=3)
a1.axvline(PI, color='0.4', lw=0.8, ls='--', zorder=1)
a1.text(PI / 2, 1.45, r'semiciclo $[0,\pi)$', ha='center', va='center', fontsize=9)
a1.text(1.5 * PI, 1.45, r'$u(\theta+\pi)=-u(\theta)$', ha='center', va='center', fontsize=9, color='0.3')
# niveles tras cada transicion
def niveles(trs, u0=0):
    out, u = [], u0
    for a, du in trs:
        out.append((a, u, u + du)); u += du
    return out
nv = niveles(tr1 + tr2)
for a, ua, ub in nv:
    if a < PI and ub > ua:          # ascenso real
        a1.plot(a, ub, '^', color=AZ, ms=6.5, zorder=5)
    elif a < PI:                    # descenso real
        a1.plot(a, ub, 'v', color=RO, ms=6.5, mfc='white', mew=1.3, zorder=5)
    elif ub > ua:                   # ascenso del segundo semiciclo = descenso + pi
        a1.plot(a, ub, '^', color=RO, ms=6.5, zorder=5)
# flechas +pi (debajo de la forma de onda)
for k, a in enumerate(dn):
    y = -1.25 - 0.17 * k
    ar = FancyArrowPatch((a, y), (a + PI, y), arrowstyle='-|>', mutation_scale=8,
                         color=RO, lw=0.9, alpha=0.8, zorder=2)
    a1.add_patch(ar)
    a1.plot([a, a], [y, -1.05 if a < 0.5 else 0], color=RO, lw=0.6, ls=':', zorder=1)
a1.text(1.25, -1.25 + 0.04, r'$+\pi$', color=RO, ha='center', va='bottom', fontsize=9)
a1.set_ylim(-1.85, 1.75)
a1.set_yticks([-1, 0, 1], ['$-1$', '$0$', '$1$'])
a1.set_ylabel(r'Nivel $u$')
a1.grid(axis='x', visible=False)
# eje virtual
a2.axvspan(0, PI, color=AZ, alpha=0.08, lw=0)
a2.axvspan(PI, 2 * PI, color=RO, alpha=0.08, lw=0)
a2.axhline(0, color='k', lw=0.8)
a2.axvline(PI, color='0.4', lw=0.8, ls='--')
for i, a in enumerate(up):
    a2.plot(a, 0, '^', color=AZ, ms=6.5, zorder=5)
    a2.text(a, 0.32, r'$\gamma_%d$' % (i + 1), color=AZ, ha='center', va='bottom')
    a1.axvline(a, color=AZ, lw=0.6, ls=':', zorder=1)
    a2.axvline(a, color=AZ, lw=0.6, ls=':', zorder=1)
for i, a in enumerate(dn):
    a2.plot(a + PI, 0, '^', color=RO, ms=6.5, zorder=5)
    a2.text(a + PI, 0.32, r'$\gamma_%d$' % (i + d + 1), color=RO, ha='center', va='bottom')
    a1.axvline(a + PI, color=RO, lw=0.6, ls=':', zorder=1)
    a2.axvline(a + PI, color=RO, lw=0.6, ls=':', zorder=1)
a2.text(0.06, -0.55, r'ascensos, $\gamma_i=\alpha_i$', color=AZ, ha='left', va='center', fontsize=9)
a2.text(PI + 0.06, -0.55, r'descensos, $\gamma_i=\alpha_i+\pi$', color=RO, ha='left', va='center', fontsize=9)
a2.set_ylim(-1, 1); a2.set_yticks([])
a2.set_ylabel(r'$\gamma$', rotation=0, labelpad=12, va='center')
a2.grid(False)
a2.set_xlim(0, 2 * PI)
a2.set_xticks([0, PI / 2, PI, 3 * PI / 2, 2 * PI],
              ['$0$', r'$\pi/2$', r'$\pi$', r'$3\pi/2$', r'$2\pi$'])
a2.set_xlabel(r'Ángulo $\theta$ [rad]')
fig.align_ylabels([a1, a2])
fig.savefig(OUT + 'fig_angulo_virtual.pdf'); fig.savefig(OUT + 'fig_angulo_virtual.png', dpi=110)
plt.close(fig)

# ------------------------------------------------------------------ contadores
casos = [
    ('Patrón factible', [0.33, 0.95, 1.65, 2.60], [0.20, 1.25, 2.05, 2.90]),
    ('Patrón infactible', [0.33, 0.95, 1.60, 2.60], [0.20, 1.68, 2.05, 2.90]),
]
fig, axs = plt.subplots(2, 2, figsize=(6.3, 3.9), sharex=True, sharey='row',
                        gridspec_kw=dict(height_ratios=[1, 1.25], hspace=0.08, wspace=0.06))
for j, (tit, A, D) in enumerate(casos):
    ax, bx = axs[0, j], axs[1, j]
    trs = sorted([(a, 1) for a in A] + [(a, -1) for a in D])
    for lim in (1.5, -1.5):
        ax.axhspan(lim, 2.6 * np.sign(lim), color=RO, alpha=0.10, lw=0)
    escalon(ax, trs, color=NE, lw=1.8, zorder=3)
    ax.set_title(tit, fontsize=10)
    ax.set_ylim(-2.4, 2.4); ax.set_yticks([-2, -1, 0, 1, 2])
    xa = [0] + sum([[a, a] for a in A], []) + [PI]
    ya = [0] + sum([[k, k + 1] for k in range(len(A))], []) + [len(A)]
    xd = [0] + sum([[a, a] for a in D], []) + [PI]
    yd = [0] + sum([[k, k + 1] for k in range(len(D))], []) + [len(D)]
    bx.plot(xa, ya, color=AZ, lw=1.8, label=r'ascensos $A(\theta)$')
    bx.plot(xd, yd, color=RO, lw=1.8, ls='--', label=r'descensos $D(\theta)$')
    bx.set_ylim(0, 4.4); bx.set_yticks(range(5))
    bx.set_xlim(0, PI); bx.set_xticks([0, PI / 2, PI], ['$0$', r'$\pi/2$', r'$\pi$'])
    bx.set_xlabel(r'Ángulo $\theta$ [rad]')
    if j == 1:
        for z in (ax, bx):
            z.axvspan(A[2], D[1], color=RO, alpha=0.25, lw=0)
        ax.annotate(r'$u=+2$', xy=(1.64, 2), xytext=(2.1, 1.95), color=RO, fontsize=9,
                    va='center', arrowprops=dict(arrowstyle='-', color=RO, lw=0.7))
        bx.annotate(r'$\gamma_{2+d}-\pi>\gamma_3$', xy=(1.64, 2.6), xytext=(0.25, 3.5), color=RO,
                    fontsize=9, arrowprops=dict(arrowstyle='-|>', color=RO, lw=0.8, mutation_scale=8))
axs[0, 0].set_ylabel(r'Nivel $u$')
axs[1, 0].set_ylabel('Transiciones')
axs[1, 0].legend(loc='upper left', fontsize=8.5)
fig.align_ylabels(axs[:, 0])
fig.savefig(OUT + 'fig_contadores.pdf'); fig.savefig(OUT + 'fig_contadores.png', dpi=110)
plt.close(fig)
print('ok')
