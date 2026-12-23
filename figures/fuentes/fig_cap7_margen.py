"""Fig. del margen armonico (Cap. 7). TDD simulada y perdidas modeladas medias de la tabla resumen del capitulo."""
from estilo import *

VE, NA = '#2e7d32', '#c77700'
fig, ax = plt.subplots(figsize=(6.0, 3.0))
ax.axvspan(5, 6.2, color=ROc, alpha=0.6, lw=0); ax.axvline(5, color=RO, lw=1.2)
ax.text(5.6, 11.75, 'fuera de\nIEEE 519', color=RO, ha='center', va='top', fontsize=9)
ax.axvline(4, color='0.35', lw=1.0, ls='--'); ax.text(3.93, 11.75, 'límite de diseño\nde la tabla', ha='right', va='top', fontsize=9, color='0.25')
ax.plot([0.6, 0.9], [10.3] * 2, color=NA, lw=2.2); ax.plot(0.75, 10.3, '^', color=NA, ms=6)
ax.text(0.10, 10.6, 'H6-GDPWM, 4050 Hz', color=NA, ha='left', va='bottom', fontsize=9.5)
ax.plot(1.2, 10.1, 's', color=AZ, ms=6); ax.text(1.36, 10.1, 'PWM, 2850 Hz', color=AZ, ha='left', va='center', fontsize=9.5)
ax.plot([1.1, 2.0], [6.8] * 2, color=VE, lw=2.2); ax.plot(1.55, 6.8, 'o', color=VE, ms=6)
ax.text(1.55, 6.45, 'RT-OPP', color=VE, ha='center', va='top', fontsize=9.5)
ax.plot(4, 6.8, 'D', color='k', ms=6, zorder=5); ax.text(4.0, 6.45, 'OPP de la tabla', ha='center', va='top', fontsize=9.5, bbox=dict(fc='white', ec='none', pad=1))
f = dict(arrowstyle='-|>', lw=1.0, color='k', mutation_scale=10)
ax.annotate('', xy=(2.1, 6.8), xytext=(3.86, 6.8), arrowprops=f); ax.text(2.98, 6.95, 'etapa en línea', ha='center', va='bottom', fontsize=9)
ax.annotate('', xy=(3.86, 7.15), xytext=(1.35, 9.75), arrowprops=dict(f, color='0.45'))
ax.text(2.75, 8.75, 'margen armónico convertido\nen menos pérdidas', color='0.3', ha='left', va='center', fontsize=9, bbox=dict(fc='white', ec='none', pad=1))
ax.set_xlim(0, 6.2); ax.set_ylim(5, 12); ax.set_xticks(range(7))
ax.set_xlabel('TDD de corriente [%]'); ax.set_ylabel('Pérdidas medias modeladas [W]')
guardar(fig, 'fig_tdd_perdidas')
