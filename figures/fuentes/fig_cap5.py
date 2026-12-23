"""Figuras del Cap. 5.
- lut_M087.json: angulos para M = 0.87 y todos los phi, extraidos de la figura vectorial del paper
  (G_raster_sw2_compact-export.svg). Verificado: a1 = 0, b1 = 0.8700 y TDD = 4.00 %.
- lut_phi0.json: barrido en M para phi = 0, digitalizado del PNG vigente (resolucion 0.003 rad, solo para graficar).
"""
import json, os
from matplotlib.colors import ListedColormap, BoundaryNorm
from estilo import *

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'datos')
LUT = {int(k): v for k, v in json.load(open(os.path.join(D, 'lut_M087.json'))).items()}
T2 = ([0, PI / 2, PI, 3 * PI / 2, 2 * PI], ['$0$', r'$\pi/2$', r'$\pi$', r'$3\pi/2$', r'$2\pi$'])


def periodo(up, dn):
    """Transiciones del periodo completo por simetria de media onda."""
    return sorted([(a, 1) for a in up] + [(a, -1) for a in dn] + [(a + PI, -1) for a in up] + [(a + PI, 1) for a in dn])


def tramos(tr):
    out, u, x0 = [], 0, 0
    for a, du in tr + [(2 * PI, 0)]:
        if u: out.append((x0, a, u))
        u += du; x0 = a
    return out


# ------------------------------------------------ patron M = 0.87, phi = 0
up, dn = LUT[0]; tr = periodo(up, dn); th = np.linspace(0, 2 * PI, 1000)
fig, ax = plt.subplots(figsize=(6.3, 2.7))
for a, b, n in tramos(tr):
    ax.fill_between([a, b], 0, n, color=AZc if n > 0 else ROc, lw=0)
escalon(ax, tr, x1=2 * PI, color='k', lw=0.9, zorder=3)
ax.plot(th, np.sin(th), color='0.35', lw=1.2, ls='--', zorder=4, label='corriente normalizada')
ax.fill_between([], [], color=AZc, label='nivel $+1$'); ax.fill_between([], [], color=ROc, label='nivel $-1$')
for x in (PI / 2, 3 * PI / 2): ax.axvline(x, color='0.55', lw=0.8, ls='-', zorder=1)
for x, y, xt in ((0.134, -1.0, 0.75), (PI + 0.134, 1.0, PI + 0.75)):
    ax.annotate('polaridad\nopuesta', xy=(x, y * 0.72), xytext=(xt, y * 0.72), fontsize=8.5, ha='left', va='center',
                arrowprops=dict(arrowstyle='-|>', lw=0.7, color='k', mutation_scale=8))
ax.set_xlim(0, 2 * PI); ax.set_ylim(-1.2, 1.62); ax.set_yticks([-1, 0, 1]); ax.set_xticks(*T2)
ax.set_ylabel(r'Nivel $u$'); ax.set_xlabel(r'Ángulo $\theta$ [rad]')
ax.legend(loc='upper right', ncol=3, fontsize=8.5, handlelength=1.6, columnspacing=1.1)
guardar(fig, 'fig_lut_patron')

# ------------------------------------------------ espectro frente a IEEE 519
Vdc, L, C, In = 750, 1e-3, 46e-6, 20
ns = np.array([n for n in range(5, 50, 2) if n % 3])
g = np.array([1 / abs(2 * PI * 50 * n * 2 * L - (2 * PI * 50 * n) ** 3 * L * L * C) for n in ns])
sp = np.array([np.hypot(np.sin(n * np.array(up)).sum() - np.sin(n * np.array(dn)).sum(),
                        np.cos(n * np.array(up)).sum() - np.cos(n * np.array(dn)).sum()) * 2 / (n * PI) for n in ns]) * Vdc / 2 * g / In * 100
lim = lambda n: 4 if n < 11 else 2 if n < 17 else 1.5 if n < 23 else 0.6 if n < 35 else 0.3
tdd = np.sqrt((sp ** 2).sum()); print('TDD %.3f %%' % tdd, dict(zip(ns.tolist(), np.round(sp, 2).tolist())))
act = np.array([s > 0.985 * lim(n) for s, n in zip(sp, ns)]); print('en el limite:', ns[act])
fig, ax = plt.subplots(figsize=(6.3, 2.6))
bl = [2, 11, 17, 23, 35, 50]; hl = [4, 2, 1.5, 0.6, 0.3]
xs, ys = [], []
for a, b, h in zip(bl[:-1], bl[1:], hl): xs += [a, b]; ys += [h, h]
ax.fill_between(xs, 0, ys, color='0.92', lw=0, zorder=0); ax.plot(xs, ys, color='k', lw=1.1, label='límite individual de IEEE 519')
ax.bar(ns[act], sp[act], width=1.1, color=RO, zorder=3, label='armónico en su límite')
ax.bar(ns[~act], sp[~act], width=1.1, color=AZ, zorder=3, label='armónico con holgura')
ax.set_xlim(2, 50); ax.set_ylim(0, 4.6); ax.set_xticks(ns); ax.tick_params(axis='x', labelsize=8.5); ax.grid(axis='x', visible=False)
ax.set_xlabel('Orden armónico $n$'); ax.set_ylabel(r'$I_n/I_{\mathrm{nom}}$ [%]'); ax.legend(loc='upper right', fontsize=8.5)
guardar(fig, 'fig_lut_espectro')

# ------------------------------------------------ mapas para todos los phi
ph = list(range(-180, 181, 15))
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 3.15), sharey=True, gridspec_kw=dict(wspace=0.07, width_ratios=[1, 1.17]))
H = np.zeros((25, 24))
for i, p in enumerate(ph):
    u, d = LUT[-180 if p == 180 else p]; t = periodo(u, d)
    for a, b, n in tramos(t): a1.fill_between([a, b], p - 6.3, p + 6.3, color='#7f9bdb' if n > 0 else '#e08a8a', lw=0)
    H[i] = np.histogram([a % (2 * PI) for a, _ in t], bins=24, range=(0, 2 * PI))[0]
print('eventos por periodo', sorted(set(H.sum(1))), 'maximo por celda', H.max())
n = int(H.max()); cm = ListedColormap(plt.get_cmap('Blues')(np.linspace(0.0, 1.0, n + 1)))
im = a2.pcolormesh(np.linspace(0, 2 * PI, 25), np.arange(-187.5, 188, 15), H, cmap=cm, norm=BoundaryNorm(np.arange(-.5, n + 1), n + 1), lw=0.3, edgecolors='w')
for ax, l in ((a1, '(a)'), (a2, '(b)')):
    for k in range(-2, 4):
        ax.plot(th, np.degrees(th - PI / 2 - k * PI), color='k', lw=1.3)
        ax.plot(th, np.degrees(th - k * PI), color='k', lw=1.3, ls=(0, (1.2, 1.4)))
    ax.set_xlim(0, 2 * PI); ax.set_ylim(-187.5, 187.5); ax.set_xticks(*T2); ax.set_yticks(range(-180, 181, 90)); ax.grid(False)
    ax.set_xlabel(r'Ángulo $\theta$ [rad]'); ax.set_title(l, fontsize=10, loc='left')
a1.set_ylabel(r'Desplazamiento $\varphi$ [°]')
cb = fig.colorbar(im, ax=a2, ticks=range(0, n + 1), pad=0.03); cb.set_label(r'Conmutaciones por cada 15°', fontsize=9.5)
guardar(fig, 'fig_lut_mapas')

# ------------------------------------------------ angulos en funcion de M
q = json.load(open(os.path.join(D, 'lut_phi0.json'))); g = np.array(q['gamma'])
fig, ax = plt.subplots(figsize=(6.3, 3.0))
for i in range(38): ax.plot(q['M'], g[i], 'o-', color=AZ if i < 19 else RO, lw=1.0, ms=2.6)
ax.plot([], [], 'o-', color=AZ, lw=1.0, ms=3, label=r'ascensos, $\gamma_1,\dots,\gamma_{19}$')
ax.plot([], [], 'o-', color=RO, lw=1.0, ms=3, label=r'descensos, $\gamma_{20},\dots,\gamma_{38}$')
ax.set_xlim(0.825, 0.915); ax.set_ylim(0, 2 * PI * 1.16); ax.set_yticks(*T2); ax.set_xticks(q['M'])
ax.set_xlabel('Índice de modulación $M$'); ax.set_ylabel(r'Ángulo $\gamma_i$ [rad]'); ax.legend(loc='upper center', ncol=2, fontsize=8.5)
print('salto maximo entre columnas [rad]: %.3f' % np.abs(np.diff(g, axis=1)).max())
guardar(fig, 'fig_lut_angulos')
