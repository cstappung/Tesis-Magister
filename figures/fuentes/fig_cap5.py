"""Figuras del Cap. 5.
- lut_M087.json: angulos para M = 0.87 y todos los phi, extraidos de la figura vectorial del paper
  (G_raster_sw2_compact-export.svg). Verificado: a1 = 0, b1 = 0.8700 y TDD = 4.00 %.
- lut_phi0.json: barrido en M para phi = 0, digitalizado del PNG vigente (resolucion 0.003 rad, solo para graficar).
"""
import json, os
from matplotlib.colors import ListedColormap, BoundaryNorm, LinearSegmentedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import MultipleLocator
import matplotlib.patheffects as pe
from estilo import *

revista()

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


def eje_theta(ax, menor=PI / 8):
    ax.set_xlim(0, 2 * PI); ax.set_xticks(*T2); ax.xaxis.set_minor_locator(MultipleLocator(menor)); ax.set_xlabel(r'Ángulo $\theta$ [rad]')


# ------------------------------------------------ patron M = 0.87, phi = 0
up, dn = LUT[0]; tr = periodo(up, dn); th = np.linspace(0, 2 * PI, 1000)
fig, ax = ejes(2.55)
for a, b, n in tramos(tr):
    ax.fill([a, a, b, b], [0, n, n, 0], fc=AZr if n > 0 else ROr, ec='none', zorder=2)
    ax.plot([a, a, b, b], [0, n, n, 0], color=AZo if n > 0 else ROo, lw=G, zorder=4)
ax.axhline(0, color='k', lw=G, zorder=3)
for l in ax.spines.values(): l.set_zorder(8)
ax.plot(th, np.sin(th), color='0.25', lw=G, zorder=5)
largo = max(tramos(tr), key=lambda t: (t[1] - t[0]) * (t[2] > 0)); print('tramo mas largo [deg]: %.1f' % np.degrees(largo[1] - largo[0]))
for x0, x1, y in ((largo[0], largo[1], 1.2), (largo[0] + PI, largo[1] + PI, -1.2)):
    for x in (x0, x1): ax.plot([x, x], [np.sign(y) * 1.05, np.sign(y) * 1.3], color='k', lw=G2)
    ax.annotate('', (x0, y), (x1, y), arrowprops=dict(arrowstyle='<|-|>', lw=G2, color='k', mutation_scale=6, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y, '63°', ha='center', va='center', bbox=dict(fc='w', ec='none', pad=1.2), zorder=6)
eje_theta(ax); ax.set_ylim(-1.45, 1.45); ax.set_yticks([-1, 0, 1], ['$-1$', '$0$', '$+1$']); ax.yaxis.set_minor_locator(MultipleLocator(0.25))
ax.set_ylabel(r'Nivel $u$')
leyenda(ax, [Patch(fc=AZr, ec=AZo), Patch(fc=ROr, ec=ROo), Line2D([], [], color='0.25', lw=G)], ['$u=+1$', '$u=-1$', 'corriente normalizada'])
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
fig, ax = ejes(2.55)
bl = [2, 10.5, 16.5, 22.5, 34.5, 50]; hl = [4, 2, 1.5, 0.6, 0.3]
xs, ys = [], []
for a, b, h in zip(bl[:-1], bl[1:], hl): xs += [a, b]; ys += [h, h]
ax.fill_between(xs, 0, ys, color='0.945', lw=0, zorder=0); ax.plot(xs, ys, color='k', lw=G, zorder=5)
for m, c in ((~act, AZo), (act, ROo)): ax.bar(ns[m], sp[m], width=0.32, fc=c, ec='none', zorder=3)
ax.set_xlim(2, 50); ax.set_ylim(0, 4.5); ax.set_xticks(ns); ax.set_yticks(range(5)); ax.yaxis.set_minor_locator(MultipleLocator(0.25))
ax.tick_params(axis='x', top=False, labelsize=9); ax.grid(axis='x', visible=False)
ax.set_xlabel('Orden armónico $n$'); ax.set_ylabel(r'$I_n$ [\% de $I_{\mathrm{nom}}$]'.replace('\\%', '%'))
ax.text(49, 3.5, r'$I_{\mathrm{TDD}}=4.0\,$%', ha='right', va='center')
leyenda(ax, [Line2D([], [], color='k', lw=G), Patch(fc=AZo, ec='none'), Patch(fc=ROo, ec='none')],
        ['límite de IEEE 519', 'bajo el límite', 'en el límite'], handlelength=1.4)
# La Fig. 5.4 de la tesis se genera ahora en MATLAB con la tabla original; esta version no se guarda.

# ------------------------------------------------ mapas para todos los phi
ph = list(range(-180, 181, 15)); alto = 3.05; w = 2.33; h = 2.2; x1 = 0.62; x2 = x1 + w + 0.2
fig = plt.figure(figsize=(ANCHO, alto)); caja = lambda x, an: [x / ANCHO, 0.46 / alto, an / ANCHO, h / alto]
a1 = fig.add_axes(caja(x1, w)); a2 = fig.add_axes(caja(x2, w)); ac = fig.add_axes(caja(x2 + w + 0.08, 0.12))
H = np.zeros((25, 24))
for i, p in enumerate(ph):
    u, d = LUT[-180 if p == 180 else p]; t = periodo(u, d)
    for a, b, n in tramos(t):
        a1.fill([a, a, b, b], [p - 5.6, p + 5.6, p + 5.6, p - 5.6], fc=AZr if n > 0 else ROr, ec=AZo if n > 0 else ROo, lw=0.35)
    H[i] = np.histogram([a % (2 * PI) for a, _ in t], bins=24, range=(0, 2 * PI))[0]
print('eventos por periodo', sorted(set(H.sum(1))), 'maximo por celda', H.max())
n = int(H.max()); cm = ListedColormap(LinearSegmentedColormap.from_list('az', ['#ffffff', '#c9d9f0', '#6f96d2', '#1f4e9e', '#0c2450'])(np.linspace(0, 1, n + 1)))
im = a2.pcolormesh(np.linspace(0, 2 * PI, 25), np.arange(-187.5, 188, 15), H, cmap=cm, norm=BoundaryNorm(np.arange(-.5, n + 1), n + 1), lw=0)
halo = [pe.Stroke(linewidth=2.4, foreground='w'), pe.Normal()]
for ax in (a1, a2):
    for k in range(-2, 4):
        ax.plot(th, np.degrees(th - PI / 2 - k * PI), color='k', lw=G, path_effects=halo)
        ax.plot(th, np.degrees(th - k * PI), color='w', lw=2.4)
        ax.plot(th, np.degrees(th - k * PI), color='k', lw=G, ls=(0, (1.5, 1.5)))
    eje_theta(ax); ax.set_ylim(-187.5, 187.5); ax.grid(False)
    ax.set_yticks(range(-180, 181, 90), ['−180°', '−90°', '0°', '90°', '180°']); ax.yaxis.set_minor_locator(MultipleLocator(45))
a2.set_yticklabels([]); a1.set_ylabel(r'Desplazamiento $\varphi$', labelpad=1)
a1.set_title('(a) Nivel del patrón', loc='left', pad=5); a2.set_title('(b) Conmutaciones por cada 15°', loc='left', pad=5)
cb = fig.colorbar(im, cax=ac, ticks=range(0, n + 1)); cb.ax.tick_params(length=0, pad=3); cb.ax.minorticks_off(); cb.outline.set_linewidth(G)
guardar(fig, 'fig_lut_mapas')

# ------------------------------------------------ angulos en funcion de M
q = json.load(open(os.path.join(D, 'lut_phi0.json'))); g = np.array(q['gamma'])
fig, ax = ejes(3.0)
for i in range(38): ax.plot(q['M'], g[i], 'o-', color=AZo if i < 19 else ROo, lw=G, ms=1.9, mew=0, clip_on=False, zorder=3)
ax.set_xlim(0.825, 0.915); ax.set_ylim(-0.12, 2 * PI + 0.12); ax.set_yticks(*T2); ax.yaxis.set_minor_locator(MultipleLocator(PI / 8)); ax.set_xticks(q['M'], ['%.2f' % m for m in q['M']])
ax.set_xlabel('Índice de modulación $M$'); ax.set_ylabel(r'Ángulo virtual $\gamma_i$ [rad]')
leyenda(ax, [Line2D([], [], color=c, marker='o', lw=G, ms=2.6, mew=0) for c in (AZo, ROo)],
        [r'ascensos, $\gamma_1$ a $\gamma_{19}$', r'descensos, $\gamma_{20}$ a $\gamma_{38}$'])
print('salto maximo entre columnas [rad]: %.3f' % np.abs(np.diff(g, axis=1)).max())
guardar(fig, 'fig_lut_angulos')
