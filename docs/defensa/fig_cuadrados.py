"""Figura del Cap. 6: efecto del cuadrado en los terminos de perdidas (funciones analiticas, normalizadas)."""
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator
from estilo import *

revista()
alto, w, h = 2.45, 2.42, 1.55
fig = plt.figure(figsize=(ANCHO, alto))
a1, a2 = (fig.add_axes([x / ANCHO, 0.46 / alto, w / ANCHO, h / alto]) for x in (0.62, 0.62 + w + 0.34))
g = np.linspace(-15, 15, 601); r = np.radians(g)
t = r / 2 + np.sin(r) / 2                       # integral de sen^2 en un pulso de ancho r centrado en el maximo
s = np.sin(r)
for ax, y in ((a1, t), (a2, s)):
    y = y / y.max()
    ax.plot(g, abs(y), color=AZo); ax.plot(g, y ** 2, color=ROo)
    ax.axvline(0, color='k', lw=G2, zorder=1)
    ax.set_xlim(-15, 15); ax.set_ylim(0, 1.05); ax.set_yticks([0, 0.5, 1]); ax.yaxis.set_minor_locator(MultipleLocator(0.1))
    ax.set_xticks(range(-15, 16, 5), [('−%d' % -v if v < 0 else '%d' % v) for v in range(-15, 16, 5)]); ax.xaxis.set_minor_locator(MultipleLocator(1))
a2.set_yticklabels([]); a1.set_ylabel('Valor normalizado')
a1.set_xlabel('Ancho del pulso [°]'); a2.set_xlabel('Distancia al cruce por cero [°]')
for ax, l, n in ((a1, '(a)', ('$|t_i|$', '$t_i^2$')), (a2, '(b)', (r'$|\sin(\gamma_i-\varphi)|$', r'$\sin^2(\gamma_i-\varphi)$'))):
    ax.set_title(l, loc='left', pad=6)
    leyenda(ax, [Line2D([], [], color=AZo), Line2D([], [], color=ROo)], list(n), ncol=2)
guardar(fig, 'fig_cuadrados')
