"""Formas de onda medidas con 20 A (Cap. 7). RT-OPP y H6-GDPWM: CSV del osciloscopio. PWM: tension del convertidor del CSV
la tension del punto medio obtenida de esa misma senal, y las demas leidas de la captura de pantalla, con la escala calibrada con la
captura equivalente del OPP."""
import gzip, json, os
from estilo import *

D = json.load(gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos_ondas.json.gz'))); revista()
VC, VG, IC, IG, PM = '#5b3f9e', '#1f6fc2', '#e07b1a', '#c8283c', '#12876f'
filas = [('vc', r'$v_{\mathrm{conv}}$ [V]', VC, (-480, 480), [-375, 0, 375], G2), ('vg', '$v_g$ [V]', VG, (-420, 420), [-300, 0, 300], G),
         ('ic', r'$i_{\mathrm{conv}}$ [A]', IC, (-36, 36), [-20, 0, 20], G2), ('ig', '$i_g$ [A]', IG, (-28, 28), [-20, 0, 20], G), ('vm', r'$v_{\mathrm{PM}}$ [V]', PM, (325, 425), [350, 375, 400], G)]
alto = 5.0; izq = 0.66; sep = 0.13; w = (ANCHO - izq - 0.10 - 2 * sep) / 3; h = 0.80; dy = 0.085; fig = plt.figure(figsize=(ANCHO, alto))
for c, (k, tit) in enumerate([('opp', 'RT-OPP, $d=19$'), ('pwm', 'PWM, 2850 Hz'), ('h6', 'H6-GDPWM, 4050 Hz')]):
    for r, (s, lab, col, yl, yt, lw) in enumerate(filas):
        ax = fig.add_axes([(izq + c * (w + sep)) / ANCHO, (alto - 0.24 - (r + 1) * h - r * dy) / alto, w / ANCHO, h / alto]); d = D[k]
        if k == 'pwm' and s != 'vc': x, y = d.get('t' + s, d['t']), d[s]
        else: dt, y = d[s]; x = (np.arange(len(y)) + 0.5) * dt * 1e3
        ax.plot(x, np.array(y, float), color=col, lw=lw, solid_joinstyle='round'); ax.set_xlim(0, 20); ax.set_ylim(*yl); ax.set_yticks(yt); ax.set_xticks([0, 5, 10, 15, 20]); ax.minorticks_on()
        ax.tick_params(labelleft=c == 0, labelbottom=r == 4, labelsize=8.5, pad=3)
        if c == 0: ax.set_ylabel(lab, fontsize=9.5); ax.yaxis.set_label_coords(-0.47 / w, 0.5)
        if r == 0: ax.set_title(tit, fontsize=9.3, pad=4)
        if r == 4: ax.set_xlabel('Tiempo [ms]', fontsize=9.5, labelpad=2)
guardar(fig, 'fig_ondas')
