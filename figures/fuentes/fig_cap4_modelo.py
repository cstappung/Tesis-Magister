"""Figuras del Cap. 4: descomposicion de la conduccion, familias de conmutacion y energias."""
from estilo import *

TX = ([0, PI / 4, PI / 2, 3 * PI / 4, PI], ['$0$', r'$\pi/4$', r'$\pi/2$', r'$3\pi/4$', r'$\pi$'])
th = np.linspace(0, PI, 3000)
phi = 0.12
g_up = [0.394, 0.508, 1.091, 2.411, 3.028]          # patron d = 5 de la Fig. 3.3
g_dn = [0.274, 0.772, 2.113, 2.708, 2.894]
tr = sorted([(a, 1) for a in g_up] + [(a, -1) for a in g_dn])
en_p = nivel(tr, th) != 0
s2 = np.sin(th - phi) ** 2

# ------------------------------------------------ descomposicion: a - b = c
fig, axs = plt.subplots(3, 1, figsize=(6.3, 4.9), sharex=True, gridspec_kw=dict(hspace=0.12))
a, b, c = axs
a.fill_between(th, 0, 2 * s2, color=ROc, lw=0); a.plot(th, 2 * s2, color=RO, lw=1.6)
y = np.where(en_p, s2, 0)
b.fill_between(th, 0, y, facecolor='#e9e9e9', edgecolor='0.45', hatch='////', lw=0)
b.plot(th, y, color='0.25', lw=1.6)
p = np.where(en_p, s2, 2 * s2)
c.fill_between(th, 0, p, where=~en_p, color=ROc, lw=0); c.fill_between(th, 0, p, where=en_p, color=AZc, lw=0)
c.plot(th, 2 * s2, color='0.5', lw=1.0, ls='--'); c.plot(th, p, color='k', lw=1.6)
for i in range(5):
    xm = (g_up[i] + g_dn[i]) / 2
    b.text(xm, np.sin(xm - phi) ** 2 + 0.16 + 0.12 * (i in (1, 3)), r'$|t_%d|$' % (i + 1), ha='center', va='bottom', fontsize=10)
for ax, t, op in zip(axs, (r'(a)  $S_2$ y $S_3$ conducen todo el período', r'(b)  ahorro de cada pulso',
                           r'(c)  pérdida de conducción del patrón'), ('', '$-$', '$=$')):
    ax.set_ylim(0, 2.7); ax.set_yticks([0, 1, 2]); letra(ax, t)
    ax.text(-0.115, 0.5, op, transform=ax.transAxes, ha='center', va='center', fontsize=19)
c.fill_between([], [], color=ROc, label='$S_2$ y $S_3$'); c.fill_between([], [], color=AZc, label='$S_1$ o $S_4$')
c.legend(loc='upper right', fontsize=8.5, handlelength=1.4, ncol=2, columnspacing=1.0)
c.set_xlim(0, PI); c.set_xticks(*TX); c.set_xlabel(r'Ángulo $\theta$ [rad]')
fig.supylabel(r'Potencia de conducción $/\,(r_{\mathrm{ds,on}}I_{\mathrm{cond}}^2)$', fontsize=10, x=-0.035)
assert np.allclose(2 * s2 - y, p)
guardar(fig, 'fig_descomposicion')

# ------------------------------------------------ dos familias de conmutacion
fig, (a0, a1, a2) = plt.subplots(3, 1, figsize=(6.3, 5.2), sharex=True,
                                 gridspec_kw=dict(height_ratios=[0.9, 1.25, 0.95], hspace=0.12))
escalon(a0, tr, color='k', lw=1.4, zorder=2)
u = 0
for x, du in tr:
    col = AZ if du > 0 else RO
    a0.annotate('', xy=(x, u + du), xytext=(x, u), zorder=4,
                arrowprops=dict(arrowstyle='-|>', color=col, lw=2.0, mutation_scale=9, shrinkA=0, shrinkB=0))
    u += du
a0.set_ylim(-1.45, 1.45); a0.set_yticks([-1, 0, 1]); a0.set_ylabel(r'Nivel $u$'); letra(a0, '(a)')
E0, E1 = 158 / 41.3 / 20, 1.0                         # E_on,0 en unidades de E_on * 20 A
for ax, g, col, cc, l, nom, sub in ((a1, g_up, AZ, AZc, '(b)', 'Ascensos', 'on'), (a2, g_dn, RO, ROc, '(c)', 'Descensos', 'off')):
    e0, e1 = (E0, E1) if sub == 'on' else (0, E1 * 23.4 / 41.3)      # misma escala, pendientes de la Tabla 4.2
    if e0: ax.axhspan(0, e0, color=cc, alpha=0.55, lw=0)
    ax.plot(th, e0 + e1 * np.abs(np.sin(th - phi)), color='0.45', lw=1.1, ls='--')
    for x in g:
        ax.plot([x, x], [0, e0 + e1 * abs(np.sin(x - phi))], color=col, lw=2.0, zorder=3)
        ax.plot(x, e0 + e1 * abs(np.sin(x - phi)), 'o', color=col, ms=5, zorder=4)
        a0.plot([x, x], [-1.45, 1.45], color=col, lw=0.5, ls=':', alpha=0.7, zorder=1)
    ax.set_ylim(0, 1.95 if e0 else 1.05)
    if e0:
        ax.set_yticks([0, e0, e0 + e1], ['$0$', r'$E_{\mathrm{on},0}$', r'$E_{\mathrm{on},0}+E_{\mathrm{on}}I_{\mathrm{cond}}$'])
    else:
        ax.set_yticks([0, e1], ['$0$', r'$E_{\mathrm{off}}I_{\mathrm{cond}}$'])
    letra(ax, l + '  %s, cada uno cuesta ' % nom + (r'$E_{\mathrm{on},0}+E_{\mathrm{on}}\,|i|$' if e0 else r'$E_{\mathrm{off}}\,|i|$'))
    ax.set_ylabel('Energía')
a2.set_xlim(0, PI); a2.set_xticks(*TX); a2.set_xlabel(r'Ángulo $\theta$ [rad]')
fig.align_ylabels([a0, a1, a2])
guardar(fig, 'fig_conmutacion')

# ------------------------------------------------ energias: hoja de datos y recta del modelo
# Puntos extraidos de la Fig. 12 de la hoja de datos CHB011M12GM4T (Rev. 3): VDD = 400 V, RG(ext) = 0, 25 C
yp = lambda v: (678.3 - np.array(v)) / 117.1
I = np.arange(20, 201, 20)
eon = yp([654.23, 651.6, 649.14, 646.85, 644.73, 642.78, 641.0, 639.39, 637.94, 636.67])
eoff = yp([677.15, 676.23, 673.61, 669.27, 663.22, 655.47, 646.01, 634.84, 621.96, 607.37])
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.3, 2.75), gridspec_kw=dict(wspace=0.30))
a1.plot(I, eon, 'o-', color=AZ, lw=1.5, ms=3.8); a1.plot(I, eoff, 's-', color=RO, lw=1.5, ms=3.6)
a1.text(118, 0.335, 'encendido', color=AZ, ha='center', va='bottom', fontsize=9.5)
a1.text(128, 0.115, 'apagado', color=RO, ha='left', va='bottom', fontsize=9.5)
a1.set_xlim(0, 210); a1.set_ylim(0, 0.68); a1.set_xticks(range(0, 201, 40))
a1.set_xlabel('Corriente conmutada [A]'); a1.set_ylabel('Energía [mJ]'); letra(a1, '(a)', x=0.03, y=0.96)
x = np.linspace(0, 1, 50)
a2.plot(x, 0.45 + 0.55 * x, color='k', lw=1.8); a2.plot(x, x, color='0.5', lw=1.3, ls='--')
a2.plot(1, 1, 'ko', ms=4.5); a2.plot(0, 0.45, 'o', color=AZ, ms=6, zorder=5, clip_on=False)
a2.annotate(r'$E_{0}$, energía a' '\ncorriente nula', xy=(0.01, 0.45), xytext=(0.09, 0.80), color=AZ, fontsize=9.5, ha='left',
            va='center', arrowprops=dict(arrowstyle='-', color=AZ, lw=0.7))
a2.annotate(r'$E_{0}+E\,|i|$', xy=(0.80, 0.89), xytext=(0.66, 1.02), ha='center', va='center', fontsize=10,
            arrowprops=dict(arrowstyle='-', color='k', lw=0.7))
a2.text(0.50, 0.24, 'recta por el origen,\npendiente excesiva', color='0.35', ha='left', va='center', fontsize=9)
a2.set_xlim(0, 1.05); a2.set_ylim(0, 1.13); a2.set_xticks([0, 1], ['$0$', r'$I_{\mathrm{cond}}$']); a2.set_yticks([0], ['$0$'])
a2.set_xlabel('Corriente conmutada'); a2.set_ylabel('Energía'); letra(a2, '(b)', x=0.03, y=0.96)
guardar(fig, 'fig_energias')
print('Eon', np.round(eon, 4)); print('Eoff', np.round(eoff, 4))
