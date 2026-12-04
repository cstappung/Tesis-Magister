# Registro de cambios de la tesis RT-OPP

Fuente única de contenido: `paper.pdf` (versión actualizada, Figs. 8–9 nuevas). La tesis de ejemplo solo se usó como referencia de estructura general; el último chequeo de n-gramas no encontró texto copiado.

## Desarrollo inicial
- Ocho capítulos, Anexo A, resumen, abstract y bibliografía apacite con las 30 referencias del paper.
- Figuras propias en matplotlib (en español): metodología, esquema de control, ángulo virtual, ganancia del LCL, conducción, convergencia en el tiempo y pesos adaptativos. Además, recortes de las figuras del paper.

## Ronda 1: cuatro revisores en paralelo (contenido Caps. 1–4, contenido Caps. 5–8, forma y estética)
- **Atribuciones y alcance:**
  - Se corrigió la atribución del ángulo virtual.
  - Se corrigió el origen de la transición ±1, que viene del ordenamiento y no de las restricciones de nivel.
  - Se moderó la afirmación de que el modelo "ordena correctamente" las estrategias y se precisó el alcance de las medias.
  - Se eliminó la mezcla de los dos ensayos de compensación.
- **Notación:** los pesos adaptativos pasan a ser κ (el paper usa θ). Se introdujo la t_i con signo.
- **Texto:** la reinicialización ya no se contradice y la demostración de la Proposición se reescribió.
- **Figuras y tablas:**
  - La figura de patrones de la LUT y la de TDD se separaron en subfiguras.
  - Nuevas tablas de resumen y de compensación.

## Ronda 2: revisores en serie, enfocados en estructura y figuras nuevas
- **Caps. 1–4:**
  - Se arregló texto que no se imprimía porque un `% TODO` estaba a mitad de línea.
  - Se precisó ε_sep frente al pulso de ancho nulo.
  - Las cifras del 36 y 34 % se describen "sobre el rango de operación", como en el paper.
  - Se agregó la tabla ZVS para i<0 y el supuesto 5 del modelo.
  - Nueva tabla de simetrías, recuadro "Conjunto factible" y tabla de parámetros de pérdidas.
  - Nuevas figuras: contadores de nivel (Cap. 3) e IEEE 519 frente a bandas de portadora (Cap. 2).
- **Caps. 5–8:**
  - El esquema de control y el observador pasan al Cap. 6, en la sección "Arquitectura en línea".
  - La continuidad de la tabla pasa a la formulación del Cap. 5.
  - La reinicialización queda como sección propia.
  - La igualdad de la fundamental se trata junto a las ecuaciones normales, con argumento KKT.
  - La sección "Balance" se fusionó con la Discusión.
  - Se corrigieron el resumen y el abstract (armónicos 11.º y 13.º, 5 kW, trabajos previos con pérdidas).
  - Nuevas tablas: costo fuera de línea y estrategias. Nueva figura: modelo + desviación.
- **Lectura global (comisión):**
  - Nueva sección "Esquema propuesto" en el Cap. 1.
  - El algoritmo y los parámetros pasan al final del Cap. 6.
  - Nueva sección "Desempeño de la etapa en tiempo real" en el Cap. 7.
  - "Lecciones" se fusionó en el Cap. 8.
  - Nueva lista de abreviaturas y símbolos.
  - Nuevas tablas: 8 puntos (verificada contra las Figs. 8–9), etapas y términos del QP.
  - Nuevas figuras: dispersión modelo–medición y margen armónico frente a pérdidas.
- **Forma y originalidad:**
  - Concordancias y calcos corregidos; cursiva en latinismos.
  - "Figura" sin abreviar en todo el texto.
  - RT-OPP se define siempre como el patrón refinado.
  - La sección "Organización del documento" pasa a llamarse "Estructura de la tesis".
  - La entrada IEEE 519 queda como @techreport.
- **Coherencia tras la reestructuración:**
  - El esquema ya no se repite tres veces.
  - Se corrigieron la discusión de g_19/g_23, el uso de ε_sep en el Cap. 6 y referencias equivocadas.
  - Se eliminó la tabla del punto nominal, que era redundante.
  - Nuevas figuras: ahorro absoluto por punto y estructura de W. Nueva tabla de contribuciones en el Cap. 8.
- **Ritmo y extensión:** la tabla y la figura por punto pasan al Anexo B. Se eliminaron la tabla de rizado y la figura de estructura de W. La tabla de etapas se adelantó al inicio del Cap. 6.

Hay copias de respaldo de cada paso en el scratchpad de la sesión (`backup_r2` … `backup_r6`).
