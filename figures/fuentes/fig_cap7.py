"""Figuras del Cap. 7. Las figuras de perdidas (mapas, mediciones, modelo y medicion) y la de compensacion de la tesis se generan ahora en MATLAB con los datos originales
(scripts en el PC del laboratorio); f_mapas, f_medicion, f_modelo_medicion y f_compensacion quedan solo como referencia y no se ejecutan. Los datos de datos_cap7.json.gz son los de las figuras del articulo:
mapas de perdidas del modelo tomados de su SVG (poligonos en ampere) y TDD y espectros medidos sobre las imagenes.
Las Figs. de medicion usan los paneles originales del articulo (medicion_*_paper.png)."""
import gzip, json, os
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Circle, Polygon, Patch, Rectangle
from matplotlib.lines import Line2D
from estilo import *

AQUI = os.path.dirname(os.path.abspath(__file__))
D = json.load(gzip.open(os.path.join(AQUI, 'datos_cap7.json.gz')))
revista()
GR = '0.45'
RT, PW, H6 = AZo, ROo, GR          # un color por estrategia en todo el capitulo
rRT, rPW, rH6 = '#4a76c0', '#d9756f', '0.72'

# puntos ensayados: Id, Iq, RT-OPP, PWM, H6 (modelo y medicion)
P = [(7.1, 7.1, 7.1, 11.8, 10.9, 13.0, 11.0, 19.0), (10, 10, 10.5, 15.9, 15.5, 18.0, 15.4, 24.2), (10, 0, 5.2, 7.7, 7.9, 9.1, 8.1, 14.8),
     (15, 0, 8.4, 10.8, 12.1, 13.3, 12.3, 19.1), (20, 0, 12.7, 15.6, 17.4, 17.7, 17.6, 24.8), (7.1, -7.1, 3.2, 6.2, 5.1, 6.6, 5.3, 11.7),
     (10, -10, 5.3, 8.3, 8.1, 9.1, 8.3, 14.3), (0, -10, 2.4, 5.7, 3.9, 6.2, 4.5, 10.4)]



def camino(pol):
    v = [q for z in pol for q in z + [z[0]]]
    return Path(v, [m for z in pol for m in [1] + [2] * (len(z) - 1) + [79]])


def panel(fig, x, y, w, alto, izq, aba):
    """Ejes como los del articulo, solo a la izquierda y abajo."""
    ax = fig.add_axes([x / ANCHO, y / alto, w / ANCHO, w / alto]); ax.grid(False)
    ax.set_xlim(-21, 21); ax.set_ylim(-21, 21); ax.set_xticks([-20, -10, 0, 10, 20]); ax.set_yticks([-20, -10, 0, 10, 20])
    for q in ('top', 'right'): ax.spines[q].set_visible(False)
    for q in ('left', 'bottom'): ax.spines[q].set_linewidth(GM)
    ax.tick_params(direction='out', labelsize=8, labelleft=izq, labelbottom=aba, pad=1.5, top=False, right=False, length=2, width=GM)
    if aba: ax.set_xticklabels(['\u221220', '', '0', '', '20'])
    if izq: ax.set_ylabel('$I_q$ [A]', fontsize=8.5, labelpad=-1)
    if aba: ax.set_xlabel('$I_d$ [A]', fontsize=8.5, labelpad=1)
    return ax


GM = 0.42              # grosor unico de las lineas de los mapas


def dibuja(ax, pan):
    """Relleno, curvas de nivel y rotulos de un mapa del articulo, sin los simbolos de maximo y minimo."""
    cl = Circle((0, 0), 20, transform=ax.transData); masc = 0
    for i, (k, c, lw, dash, pol) in enumerate(pan):
        if k == 'f' and c == '#ffffff': masc += 1; continue
        if k == 'g': ax.add_patch(PathPatch(camino(pol), fc=c, ec='none', zorder=900, clip_on=False))
        elif masc == 0 and k == 'f': ax.add_patch(PathPatch(camino(pol), fc=c, ec=c, lw=0.1, zorder=i, clip_path=cl))
        elif masc == 0: ax.add_line(Line2D(*zip(*pol[0]), color=c, lw=GM, zorder=i, clip_path=cl))
    ax.add_patch(Circle((0, 0), 10, fc='w', ec='k', lw=GM, zorder=800)); ax.add_patch(Circle((0, 0), 20, fc='none', ec='k', lw=GM, zorder=800))


def barra(fig, x, y, w, alto, b):
    """Escala de color horizontal sobre los mapas."""
    n = len(b['col']); ax = fig.add_axes([x / ANCHO, y / alto, w / ANCHO, 0.07 / alto]); ax.grid(False)
    for i, c in enumerate(b['col']): ax.add_patch(Rectangle((i / n, 0), 1.02 / n, 1, fc=c, ec='none'))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_yticks([]); ax.xaxis.tick_top(); ax.minorticks_off()
    for q in ax.spines.values(): q.set_linewidth(GM)
    ax.set_xticks([(t - b['v0']) / (b['v1'] - b['v0']) for t in b['t']], [str(t) for t in b['t']]); ax.tick_params(direction='out', labelsize=8, pad=1, length=2, width=GM, bottom=False)


def f_mapas():
    """Una modulacion por fila y una perdida por columna, para aprovechar el ancho de la pagina."""
    w, sep, x0 = 1.60, 0.13, 0.74; alto = 0.24 + 0.32 + 4 * w + 3 * 0.09 + 0.36; fig = plt.figure(figsize=(ANCHO, alto)); M = D['mapas']['resumen']
    X = [x0 + i * (w + sep) for i in range(3)]; Y = [alto - 0.56 - w - i * (w + 0.09) for i in range(4)]; letra = iter('abcdefghijkl')
    for f, tit in enumerate(['RT-OPP, $d=19$', 'PWM, 2850 Hz', 'H6-GDPWM, 4050 Hz', 'Menores pérdidas']):
        for c, col in enumerate(['Conducción [W]', 'Conmutación [W]', 'Totales [W]']):
            ax = panel(fig, X[c], Y[f], w, alto, c == 0, f == 3); P = M[f'{c}{f}']; g = [i for i, e in enumerate(P) if e[0] == 'g'][-3:]; P = [e for i, e in enumerate(P) if i not in g]
            if f < 3: dibuja(ax, P)
            else:
                cl = Circle((0, 0), 20, transform=ax.transData); ax.add_patch(Circle((0, 0), 20, fc=AZr, ec='none', zorder=0))
                for k, cc, lw, da, pol in P:
                    if k == 'f' and cc == '#fdecd6':
                        for z in pol:
                            if max(np.hypot(*np.array(z).T)) > 9: ax.add_patch(Polygon(z, fc='0.62', ec='none', zorder=1, clip_path=cl))
                ax.add_patch(Circle((0, 0), 10, fc='w', ec='k', lw=GM, zorder=2)); ax.add_patch(Circle((0, 0), 20, fc='none', ec='k', lw=GM, zorder=3))
                ax.text(0, 14.6, 'RT-OPP', fontsize=8.8, ha='center', va='center', zorder=4)
                if c == 0:
                    ax.add_patch(Rectangle((-4.6, -1.3), 2.6, 2.6, fc='0.62', ec='k', lw=GM, zorder=4)); ax.text(-1.0, -0.1, 'H6', fontsize=8.8, ha='left', va='center', zorder=4)
            ax.text(-20.4, 18.2, f'({next(letra)})', fontsize=8.3, ha='left', va='center', zorder=950)
            if f == 0:
                fig.text((X[c] + w / 2) / ANCHO, (alto - 0.13) / alto, col, ha='center', va='center', fontsize=9.5); barra(fig, X[c], Y[0] + w + 0.06, w, alto, D['barras'][f'resumen{c}'])
        fig.text(0.13 / ANCHO, (Y[f] + w / 2) / alto, tit, rotation=90, ha='center', va='center', fontsize=9.3)
    guardar(fig, 'fig_perdidas_mapas')


def f_medicion(k, nombre, tit, dif):
    """Paneles originales del articulo, recortados de su imagen, con los rotulos en castellano."""
    from PIL import Image
    im = Image.open(os.path.join(AQUI, f'medicion_{k}_paper.png')).convert('RGB'); e = im.width / 177.447 * 0.352778
    X0, Y0 = [48, 174, 344, 514], [29.5, 149.5]; m = 4.5; lado = 110 + 2 * m; w = 1.25; W = w * lado / 110
    alto = 0.20 + 0.30 + 2 * w + 0.09 + 0.36; fig = plt.figure(figsize=(ANCHO, alto)); X = [0.60 + i * (w + 0.09) for i in range(4)]; Y = [alto - 0.52 - w, alto - 0.52 - 2 * w - 0.09]
    for r, fila in enumerate(['Modelo', 'Medición']):
        for c, t in enumerate([tit, 'RT-OPP, $d=19$', dif, 'Reducción [%]']):
            a, b = (X0[c] - m) * 0.75 - 0.834256, (Y0[r] - m) * 0.75 - 11.5128
            q = [int(round(z * e)) for z in (a, b, a + 0.75 * lado, b + 0.75 * lado)]
            ax = fig.add_axes([(X[c] - w * m / 110) / ANCHO, (Y[r] - w * m / 110) / alto, W / ANCHO, W / alto]); ax.axis('off')
            ax.imshow(im.crop(q), extent=(-m, 110 + m, -m, 110 + m), interpolation='none'); ax.set_xlim(-m, 110 + m); ax.set_ylim(-m, 110 + m)
            if r == 0: ax.add_patch(Rectangle((-m - 1, 110.6), lado + 2, m + 1, fc='w', ec='none')); fig.text((X[c] + w / 2) / ANCHO, (alto - 0.11) / alto, t, fontsize=9.2, ha='center', va='center')
            pos = lambda v: 55 + v * 104.762 / 40
            if r == 1:
                for v in (-20, 0, 20): ax.text(pos(v) + (3 if v < 0 else 0), -4, str(v).replace('-', '\u2212'), fontsize=8.3, ha='center', va='top')
                ax.text(55, -14, '$I_d$ [A]', fontsize=9, ha='center', va='top')
            if c == 0:
                for v in (-20, -10, 0, 10, 20): ax.text(-4, pos(v), str(v).replace('-', '\u2212'), fontsize=8.3, ha='right', va='center')
                ax.text(-19, 55, '$I_q$ [A]', fontsize=9, ha='right', va='center', rotation=90)
        fig.text(0.09 / ANCHO, (Y[r] + w / 2) / alto, fila, rotation=90, ha='center', va='center', fontsize=9.5)
    for i, (x, l) in enumerate([(X[0], X[1] - X[0] + w), (X[2], w), (X[3], w)]): barra(fig, x, Y[0] + w + 0.06, l, alto, D['barras'][('pwm' if k == 'pwm' else 'gdpwm') + str(i)])
    fig.savefig(nombre + '.pdf', dpi=700); fig.savefig(nombre + '.png', dpi=130); plt.close(fig)


ESC = [(1.5, 4), (10.5, 4), (10.5, 2), (16.5, 2), (16.5, 1.5), (22.5, 1.5), (22.5, 0.6), (34.5, 0.6), (34.5, 0.3), (50.5, 0.3)]


def barras_esp(ax, series, an, ymax):
    ax.axvspan(50.5, 62, fc='0.93', ec='none', zorder=0); ax.plot(*zip(*ESC), color='k', lw=G, zorder=4)
    m = len(series)
    for i, (dat, r, b) in enumerate(series):
        n = np.array([x[0] for x in dat]); h = np.array([x[1] for x in dat])
        ax.bar(n + (i - (m - 1) / 2) * an, np.minimum(h, ymax * 1.1), an, fc=r, ec=b, lw=G2, zorder=3)
    ax.set_xlim(0, 61.5); ax.set_ylim(0, ymax); ax.set_xticks(range(5, 61, 5)); ax.minorticks_on(); ax.set_xticks([n for n in range(1, 61) if n % 5], minor=True)
    ax.set_xlabel('Orden armónico $n$'); ax.set_ylabel(r'Magnitud [% de $I_{\mathrm{nom}}$]')


def f_tdd():
    fig, ax = ejes(1.95); p = [1.225 * i for i in range(1, 9)]; T = D['tdd']
    for k, c, m in (('h6', H6, 's'), ('pwm', PW, 'o'), ('rt', RT, '^')): ax.plot(p, T[k], color=c, marker=m, ms=4.2, mfc='w', mew=G, zorder=4)
    ax.axhline(5, color='k', lw=G); ax.text(9.9, 4.85, 'Límite de IEEE 519', ha='right', va='top', fontsize=9)
    ax.set_xlim(0, 10); ax.set_ylim(0, 5.6); ax.set_xticks([0, 2, 4, 6, 8, 10]); ax.set_yticks(range(6)); ax.minorticks_on()
    ax.set_xlabel('Potencia de salida [kW]'); ax.set_ylabel('TDD [%]')
    leyenda(ax, [Line2D([], [], color=c, marker=m, ms=4.2, mfc='w', mew=G) for c, m in ((RT, '^'), (PW, 'o'), (H6, 's'))], ['RT-OPP', 'PWM, 2850 Hz', 'H6-GDPWM, 4050 Hz'], ncol=3)
    guardar(fig, 'fig_tdd')


def f_espectro():
    fig, ax = ejes(2.45); E = D['espectro']
    barras_esp(ax, [(E['rt'], rRT, RT), (E['pwm'], rPW, PW), (E['h6'], rH6, '0.35')], 0.36, 4.5); ax.set_yticks(range(5))
    leyenda(ax, [Patch(fc=rRT, ec=RT), Patch(fc=rPW, ec=PW), Patch(fc=rH6, ec='0.35'), Line2D([], [], color='k')], ['RT-OPP', 'PWM', 'H6-GDPWM', 'Límite de IEEE 519'])
    ax.text(56, 4.2, '$n>50$', ha='center', va='top', fontsize=9.5, color='0.3'); guardar(fig, 'fig_espectro')


def f_compensacion():
    from PIL import Image
    im = Image.open(os.path.join(AQUI, 'ondas_medidas.png')).convert('RGB'); alto = 4.85; h = 0.69; fig = plt.figure(figsize=(ANCHO, alto))
    xs, xe = 243, 4165; caja = [(78, 612), (678, 1212), (1278, 1812)]
    lims = [((-391.6, 391.6), [-200, 0, 200], 'Tensión [V]'), ((-20, 20), [-20, -10, 0, 10, 20], 'Corriente [A]'), ((-460, 460), [-400, 0, 400], 'Tensión [V]')]
    for i, ((a, b), (yl, yt, lab)) in enumerate(zip(caja, lims)):
        ax = fig.add_axes([0.62 / ANCHO, (alto - 0.24 - (i + 1) * h - i * 0.10) / alto, (ANCHO - 0.75) / ANCHO, h / alto]); ax.grid(False)
        ax.imshow(im.crop((xs, a, xe, b)), extent=(0, 0.6, *yl), aspect='auto', interpolation='none', zorder=0)
        ax.set_xlim(0, 0.6); ax.set_ylim(*yl); ax.set_yticks(yt); ax.set_xticks([0, .1, .2, .3, .4, .5, .6], ['0', '0.1', '0.2', '0.3', '0.4', '0.5', '0.6'])
        ax.set_ylabel(lab, fontsize=9.5); ax.yaxis.set_label_coords(-0.44 / (ANCHO - 0.75), 0.5); ax.tick_params(labelbottom=i == 2)
        ax.axvline(0.3, color='k', lw=G, ls=(0, (6, 3)))
        if i == 0:
            ax.text(0.15, yl[1] * 1.05, '(a) Sin compensación', ha='center', va='bottom', fontsize=9.5); ax.text(0.45, yl[1] * 1.05, '(b) Con compensación', ha='center', va='bottom', fontsize=9.5)
    ax.set_xlabel('Tiempo [s]', labelpad=2)
    ax = fig.add_axes([0.62 / ANCHO, 0.44 / alto, (ANCHO - 0.75) / ANCHO, 1.13 / alto]); C = D['compensacion']
    barras_esp(ax, [(C['sin'], rPW, PW), (C['con'], rRT, RT)], 0.4, 5)
    ax.yaxis.set_label_coords(-0.44 / (ANCHO - 0.75), 0.5); ax.set_yticks(range(6))
    for n, v in ((5, 25.3), (7, 14.2)): ax.annotate(f'{v}', xy=(n - 0.2, 5), xytext=(n - 0.2 + (0.75 if n == 7 else -0.55), 5.1), ha='center', va='bottom', fontsize=8.5, annotation_clip=False)
    leyenda(ax, [Patch(fc=rPW, ec=PW), Patch(fc=rRT, ec=RT), Line2D([], [], color='k')], ['Sin (TDD 29.5 %)', 'Con (TDD 3.9 %)', 'Límite de IEEE 519'], ncol=3)
    ax.text(56, 4.7, '$n>50$', ha='center', va='top', fontsize=9.5, color='0.3'); fig.text(0.62 / ANCHO, 1.63 / alto, '(c)', fontsize=9.5, ha='left', va='bottom')
    fig.savefig('fig_compensacion.pdf', dpi=600); fig.savefig('fig_compensacion.png', dpi=130); plt.close(fig)


def f_modelo_medicion():
    alto = 2.75; fig = plt.figure(figsize=(ANCHO, alto)); w = 2.15; ax = fig.add_axes([(ANCHO - w) / 2 / ANCHO, 0.46 / alto, w / ANCHO, w / alto * 0.96])
    x = np.array([0, 26]); ax.plot(x, x, color='k', lw=G)
    for j, c, m, d in ((6, H6, 's', 7.0), (4, PW, 'o', 1.5), (2, RT, '^', 3.4)):
        ax.plot(x, x + d, color=c, lw=G, ls=(0, (5, 2.5))); ax.plot([p[j] for p in P], [p[j + 1] for p in P], m, color=c, ms=4.4, mfc='w', mew=G, zorder=4)
    ax.set_xlim(0, 20); ax.set_ylim(0, 26); ax.set_xticks([0, 5, 10, 15, 20]); ax.set_yticks([0, 5, 10, 15, 20, 25]); ax.minorticks_on()
    ax.set_xlabel('Pérdidas del modelo [W]'); ax.set_ylabel('Pérdidas medidas [W]')
    l = ax.legend([Line2D([], [], color=c, marker=m, ms=4.4, mfc='w', mew=G, ls=(0, (5, 2.5))) for c, m in ((H6, 's'), (RT, '^'), (PW, 'o'))] + [Line2D([], [], color='k')],
                  ['H6-GDPWM, $+7.0$ W', 'RT-OPP, $+3.4$ W', 'PWM, $+1.5$ W', 'Medición = modelo'], loc='center left', bbox_to_anchor=(1.05, 0.5), borderaxespad=0); l.get_frame().set_linewidth(G)
    b = ax.get_position(); ax.set_position([1.02 / ANCHO, b.y0, w / ANCHO, b.height]); guardar(fig, 'fig_modelo_medicion')


if __name__ == '__main__':
    f_tdd(); f_espectro()
