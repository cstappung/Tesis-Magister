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


# =============================================== conduccion por dispositivo (d = 4)
phi = 0.12
g_up = [0.423, 0.714, 1.423, 2.554]
g_dn = [0.132, 1.104, 2.224, 2.906]          # gamma_{i+d} - pi
d = 4
tr = sorted([(a, 1) for a in g_up] + [(a, -1) for a in g_dn])
u = nivel(tr, th)
s2 = np.sin(th - phi) ** 2
p = np.where(u == 0, 2 * s2, s2)

fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.3, 4.4), sharex=True,
                             gridspec_kw=dict(height_ratios=[1.15, 1], hspace=0.08))
a1.fill_between(th, 0, p, where=(u == 0), color=ROc, lw=0, step=None)
a1.fill_between(th, 0, p, where=(u != 0), color=AZc, lw=0)
a1.fill_between(th, s2, 2 * s2, where=(u != 0), facecolor='none', edgecolor=AZ, hatch='////', lw=0, alpha=0.6)
a1.plot(th, 2 * s2, color='0.4', lw=1.1, ls='--')
a1.plot(th, p, color='k', lw=1.5)
a1.fill_between([], [], color=ROc, label=r'$S_2$ y $S_3$ en serie, estado O')
a1.fill_between([], [], color=AZc, label=r'$S_1$ o $S_4$, un dispositivo')
a1.fill_between([], [], facecolor='none', edgecolor=AZ, hatch='////', lw=0, label=r'ahorro del pulso, $|t_i|$')
a1.plot([], [], color='0.4', lw=1.1, ls='--', label=r'estado O todo el período')
a1.set_ylim(0, 2.9); a1.set_yticks([0, 1, 2])
a1.set_ylabel(r'$p_{\mathrm{cond}}\,/\,(r_{\mathrm{ds,on}}I_{\mathrm{cond}}^2)$')
a1.legend(loc='upper left', fontsize=8.3, ncol=2, handlelength=1.6, columnspacing=1.0)

# patron con dispositivos
for a, b, n in zip(sorted(g_dn + g_up)[::1][:-1], sorted(g_dn + g_up)[1:], range(10)):
    pass
for i in range(d):
    l, r = sorted((g_up[i], g_dn[i]))
    n = 1 if g_up[i] < g_dn[i] else -1
    a2.fill_between([l, r], 0, n, color=AZc, lw=0)
    a2.text((l + r) / 2, n / 2, '$S_1$' if n > 0 else '$S_4$', ha='center', va='center', color=AZ, fontsize=11)
# tramos en O
x0 = 0
for a in sorted(g_up + g_dn) + [PI]:
    if nivel(tr, np.array([(x0 + a) / 2]))[0] == 0 and a - x0 > 1e-3:
        a2.plot([x0, a], [0, 0], color=RO, lw=4.5, solid_capstyle='butt', alpha=0.85, zorder=2)
    x0 = a
a2.text(1.26, -0.28, '$S_2$ y $S_3$', ha='center', va='top', color=RO, fontsize=10.5)
escalon(a2, tr, color='k', lw=1.5, zorder=3)
for i, a in enumerate(g_up):
    a2.text(a, 1.08 if nivel(tr, np.array([a + 1e-4]))[0] > 0 else -1.08, r'$\gamma_%d$' % (i + 1),
            ha='center', va='bottom' if nivel(tr, np.array([a + 1e-4]))[0] > 0 else 'top', color=AZ, fontsize=9.5)
for i, a in enumerate(g_dn):
    pos = nivel(tr, np.array([a - 1e-4]))[0] > 0
    a2.text(a, 1.08 if pos else -1.08, r'$\gamma_{%d+d}-\pi$' % (i + 1), ha='center',
            va='bottom' if pos else 'top', color=RO, fontsize=9.5)
a2.set_ylim(-1.75, 1.75); a2.set_yticks([-1, 0, 1])
a2.set_ylabel(r'Nivel $u$')
a2.set_xlim(0, PI); a2.set_xticks(*TX)
a2.set_xlabel(r'Ángulo $\theta$ [rad]')
fig.align_ylabels([a1, a2])
fig.savefig(OUT + 'fig_conduccion.pdf'); fig.savefig(OUT + 'fig_conduccion.png', dpi=130)
plt.close(fig)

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
