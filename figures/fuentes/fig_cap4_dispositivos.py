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
    'axes.linewidth': 0.8, 'axes.grid': True, 'grid.color': '0.87', 'grid.linewidth': 0.6,
    'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
    'legend.frameon': True, 'legend.edgecolor': '0.3', 'legend.fancybox': False,
    'savefig.bbox': 'tight', 'savefig.pad_inches': 0.03})
AZ, RO = '#1f4fbf', '#c62828'
AZc, ROc = '#c9d6f2', '#efb9b9'
PI = np.pi
OUT = './'
TX = ([0, PI / 4, PI / 2, 3 * PI / 4, PI], ['$0$', r'$\pi/4$', r'$\pi/2$', r'$3\pi/4$', r'$\pi$'])
th = np.linspace(0, PI, 2000)


def nivel(tr, x):
    u = np.zeros_like(x)
    for a, du in tr:
        u += du * (x >= a)
    return u


def escalon(ax, tr, **kw):
    xs, ys, u = [0], [0], 0
    for a, du in tr:
        xs += [a, a]; ys += [u, u + du]; u += du
    xs.append(PI); ys.append(u)
    ax.plot(xs, ys, **kw)


# =============================================== conduccion (patron d = 5 de la Fig. 3.3)
phi = 0.12
d = 5
g_up = [0.394, 0.508, 1.091, 2.411, 3.028]
g_dn = [0.274, 0.772, 2.113, 2.708, 2.894]          # gamma_{i+d} - pi
tr = sorted([(a, 1) for a in g_up] + [(a, -1) for a in g_dn])
u = nivel(tr, th)
s2 = np.sin(th - phi) ** 2
p = np.where(u == 0, 2 * s2, s2)
pulsos = [(min(a, b), max(a, b), 1 if a < b else -1) for a, b in zip(g_up, g_dn)]
bordes = [0] + sorted(g_up + g_dn) + [PI]
tramos_O = [(a, b) for a, b in zip(bordes[:-1], bordes[1:]) if nivel(tr, np.array([(a + b) / 2]))[0] == 0]


def letra(ax, t, y=0.93):
    ax.text(0.012, y, t, transform=ax.transAxes, ha='left', va='top', fontsize=10, zorder=9,
            bbox=dict(fc='white', ec='none', pad=1))


# --------------------------- figura 1: que dispositivo conduce en cada tramo
fig, (a1, a2, a3) = plt.subplots(3, 1, figsize=(6.3, 5.3), sharex=True,
                                 gridspec_kw=dict(height_ratios=[1.25, 0.85, 1.15], hspace=0.08))
for l, r, n in pulsos:
    a1.fill_between([l, r], 0, n, color=AZc, lw=0)
escalon(a1, tr, color='k', lw=1.6, zorder=3)
v = 0
for a, du in tr:
    a1.plot([a, a], [v, v + du], color=AZ if du > 0 else RO, lw=2.0, zorder=4, solid_capstyle='butt')
    v += du
for i, (a, b) in enumerate(zip(g_up, g_dn)):
    pos = a < b
    y, va = (1.1, 'bottom') if pos else (-1.1, 'top')
    ha_a, ha_b = ('center', 'center') if pos else ('left', 'right')
    if i == 1:
        ha_b = 'left'
    a1.text(a + (0 if ha_a == 'center' else -0.01), y, r'$\gamma_%d$' % (i + 1), color=AZ, ha=ha_a, va=va)
    a1.text(b + {0: 0.03, 1: -0.05}.get(i, 0), y, r'$\gamma_{%d+d}\!-\!\pi$' % (i + 1), color=RO, ha=ha_b, va=va,
            fontsize=9)
a1.set_ylim(-1.75, 1.75); a1.set_yticks([-1, 0, 1]); a1.set_ylabel(r'Nivel $u$')
letra(a1, '(a)')

filas = {'S1': 2, 'O': 1, 'S4': 0}
for l, r, n in pulsos:
    f = filas['S1'] if n > 0 else filas['S4']
    a2.fill_between([l, r], f - 0.33, f + 0.33, color=AZ, lw=0, alpha=0.85, zorder=3)
for l, r in tramos_O:
    a2.fill_between([l, r], 0.67, 1.33, color=RO, lw=0, alpha=0.85, zorder=3)
for a in g_up + g_dn:
    for ax in (a2, a3):
        ax.axvline(a, color='0.6', lw=0.6, ls=(0, (2, 2)), zorder=1)
a2.set_ylim(-0.6, 2.6); a2.set_yticks([0, 1, 2], ['$S_4$', '$S_2$ y $S_3$', '$S_1$'])
a2.set_ylabel('Conduce'); a2.grid(False)
letra(a2, '(b)')

a3.fill_between(th, 0, p, where=(u == 0), color=ROc, lw=0)
a3.fill_between(th, 0, p, where=(u != 0), color=AZc, lw=0)
a3.plot(th, p, color='k', lw=1.5)
a3.fill_between([], [], color=AZc, label=r'$S_1$ o $S_4$')
a3.fill_between([], [], color=ROc, label=r'$S_2$ y $S_3$ en serie')
a3.set_ylim(0, 2.3); a3.set_yticks([0, 1, 2])
a3.set_ylabel(r'$p\,/\,(r_{\mathrm{ds,on}}I_{\mathrm{cond}}^2)$')
a3.legend(loc='upper right', fontsize=8.5, handlelength=1.5)
letra(a3, '(c)')
a3.set_xlim(0, PI); a3.set_xticks(*TX); a3.set_xlabel(r'Ángulo $\theta$ [rad]')
fig.align_ylabels([a1, a2, a3])
fig.savefig(OUT + 'fig_conduccion.pdf'); fig.savefig(OUT + 'fig_conduccion.png', dpi=130)
plt.close(fig)

# --------------------------- figura 2: descomposicion paso a paso
en_p = (u != 0)
pasos = [('(a)', r'$S_2$ y $S_3$ todo el período', 2 * s2, np.ones_like(en_p), ROc, RO, ''),
         ('(b)', r'se resta $S_2$ y $S_3$ en los pulsos', 2 * s2, en_p, ROc, RO, '$-$'),
         ('(c)', r'se suma $S_1$ o $S_4$ en los pulsos', s2, en_p, AZc, AZ, '$+$'),
         ('(d)', r'resultado', p, None, None, None, '$=$')]
fig, axs = plt.subplots(4, 1, figsize=(6.3, 5.9), sharex=True, gridspec_kw=dict(hspace=0.10))
for ax, (l, t, y, m, cf, cl, op) in zip(axs, pasos):
    if m is not None:
        ax.fill_between(th, 0, y, where=m, color=cf, lw=0)
        ax.plot(th, np.where(m, y, 0), color=cl, lw=1.5)
    else:
        ax.fill_between(th, 0, y, where=~en_p, color=ROc, lw=0)
        ax.fill_between(th, 0, y, where=en_p, color=AZc, lw=0)
        ax.fill_between(th, s2, 2 * s2, where=en_p, facecolor='none', edgecolor='0.45', hatch='////', lw=0)
        ax.plot(th, 2 * s2, color='0.4', lw=1.1, ls='--')
        ax.plot(th, y, color='k', lw=1.5)
        for i in (2, 3):
            xm = (pulsos[i][0] + pulsos[i][1]) / 2
            ax.text(xm, 1.5 * np.sin(xm - phi) ** 2, r'$|t_%d|$' % (i + 1), ha='center', va='center',
                    fontsize=9.5, zorder=6, bbox=dict(fc='white', ec='none', pad=1.2))
    ax.set_ylim(0, 2.75); ax.set_yticks([0, 1, 2])
    ax.text(0.012, 0.92, l + '  ' + t, transform=ax.transAxes, ha='left', va='top', fontsize=10, zorder=9,
            bbox=dict(fc='white', ec='none', pad=1))
    if op:
        ax.text(-0.115, 0.5, op, transform=ax.transAxes, ha='center', va='center', fontsize=17)
axs[-1].set_xlim(0, PI); axs[-1].set_xticks(*TX); axs[-1].set_xlabel(r'Ángulo $\theta$ [rad]')
fig.supylabel(r'Potencia de conducción $/\,(r_{\mathrm{ds,on}}I_{\mathrm{cond}}^2)$', fontsize=10, x=-0.035)
fig.savefig(OUT + 'fig_descomposicion.pdf'); fig.savefig(OUT + 'fig_descomposicion.png', dpi=130)
plt.close(fig)

# control numerico: (a) - (b) + (c) = (d), y Simpson frente a la primitiva
G = lambda x: x / 2 - np.sin(2 * x) / 4
f = lambda x: np.sin(x - phi) ** 2
exa = sum(abs(G(b - phi) - G(a - phi)) for a, b in zip(g_up, g_dn))
sim = sum(abs(b - a) / 6 * (f(a) + 4 * f((a + b) / 2) + f(b)) for a, b in zip(g_up, g_dn))
num = np.trapezoid(p, th) / PI
print('media numerica %.5f, formula %.5f, Simpson %.5f' % (num, 1 - exa / PI, 1 - sim / PI))
assert np.allclose(2 * s2 - np.where(en_p, 2 * s2, 0) + np.where(en_p, s2, 0), p)

# =============================================== corriente conmutada (d = 9)
phi = 0.11
px = lambda v: (np.array(v) - 108) * PI / 647
g_up = list(px([150, 178, 228, 288, 398, 540, 612, 698, 733]))
g_dn = list(px([137, 190, 258, 378, 510, 600, 665, 712, 722]))
tr = sorted([(a, 1) for a in g_up] + [(a, -1) for a in g_dn])
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.3, 4.0), sharex=True,
                             gridspec_kw=dict(height_ratios=[1.3, 1], hspace=0.08))
a1.plot(th, np.abs(np.sin(th - phi)), color='0.4', lw=1.2, ls='--', label=r'$|i(\theta)|/I_{\mathrm{cond}}$')
for a in g_up:
    a1.plot([a, a], [0, abs(np.sin(a - phi))], color=AZ, lw=2.0, solid_capstyle='butt')
for a in g_dn:
    a1.plot([a, a], [0, abs(np.sin(a - phi))], color=RO, lw=2.0, solid_capstyle='butt')
a1.plot([], [], color=AZ, lw=2.0, label=r'ascenso, $E_{\mathrm{on}}$')
a1.plot([], [], color=RO, lw=2.0, label=r'descenso, $E_{\mathrm{off}}$')
a1.set_ylim(0, 1.35); a1.set_yticks([0, 0.5, 1])
a1.set_ylabel('Corriente conmutada\n[p.u.]')
a1.legend(loc='upper left', fontsize=8.5, ncol=3)
escalon(a2, tr, color='k', lw=1.3, zorder=2)
u = 0
for a, du in tr:
    a2.plot([a, a], [u, u + du], color=AZ if du > 0 else RO, lw=2.0, zorder=3, solid_capstyle='butt')
    u += du
a2.set_ylim(-1.5, 1.5); a2.set_yticks([-1, 0, 1])
a2.set_ylabel(r'Nivel $u$')
a2.set_xlim(0, PI); a2.set_xticks(*TX)
a2.set_xlabel(r'Ángulo $\theta$ [rad]')
fig.align_ylabels([a1, a2])
fig.savefig(OUT + 'fig_conmutacion.pdf'); fig.savefig(OUT + 'fig_conmutacion.png', dpi=130)
print('ok')
