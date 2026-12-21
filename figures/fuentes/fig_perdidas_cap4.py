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
AZ, RO, VE = '#1f4fbf', '#c62828', '#2e7d32'
PI = np.pi
OUT = './'
TX = ([0, PI / 4, PI / 2, 3 * PI / 4, PI], ['$0$', r'$\pi/4$', r'$\pi/2$', r'$3\pi/4$', r'$\pi$'])
th = np.linspace(0, PI, 1000)

# ---------------------------------------------- costo en vatios sobre el semiciclo
rds, I, f1 = 11e-3, 20.0, 50.0
Eon, Eoff = 86.0e-6, 4.23e-6
c = rds * I ** 2
w = 10.0                                   # ancho del pulso [grados]
phi = 0.0
ahorro = c / PI * np.deg2rad(w) * np.sin(th - phi) ** 2
k_on = 2 * f1 * I * Eon * np.abs(np.sin(th - phi))
k_off = 2 * f1 * I * Eoff * np.abs(np.sin(th - phi))
fig, ax = plt.subplots(figsize=(6.3, 2.8))
ax.plot(th, ahorro, color=VE, lw=1.8, label=r'ahorro de conducción de un pulso de $%g^\circ$' % w)
ax.plot(th, k_on, color=AZ, lw=1.8, label=r'costo de un ascenso, $E_{\mathrm{on}}$')
ax.plot(th, k_off, color=RO, lw=1.8, ls='--', label=r'costo de un descenso, $E_{\mathrm{off}}$')
ax.set_xlim(0, PI); ax.set_ylim(0, 0.4)
ax.set_xticks(*TX)
ax.set_xlabel(r'Posición en el semiciclo, $\theta$ [rad]')
ax.set_ylabel('Potencia [W]')
ax.legend(loc='upper left', fontsize=8.5)
fig.savefig(OUT + 'fig_costo_angulo.pdf'); fig.savefig(OUT + 'fig_costo_angulo.png', dpi=130)
print('ahorro max %.3f W, ascenso max %.3f W, descenso max %.4f W' % (ahorro.max(), k_on.max(), k_off.max()))
