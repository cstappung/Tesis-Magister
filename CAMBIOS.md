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

## Actualización según el paper (repositorio `Paper-Magister`, versión del 3 de diciembre de 2026)
- **Figuras reemplazadas por las del paper:**
  - Patrones de la LUT (Figs. 5.1 a 5.3): son los paneles de la Fig. 5 nueva, recortados sin los rótulos (a)–(d).
  - Montaje experimental, con los subíndices corregidos.
  - TDD y espectro simulados, en alta resolución.
  - Mapas de pérdidas, comparaciones con SV-GDPWM y PWM, y compensación de armónicos (ahora una sola imagen).
  - Patrón d = 5 y topología T-Type (en PDF vectorial).
- **Fig. 6.1 regenerada:** una iteración Gauss–Newton se reparte en cinco períodos de control (1 ms; `M_CYC = 5` en el código), así que un período fundamental tiene 20 iteraciones, no 100. El texto ahora dice "una iteración por actualización con costo fijo por período de control" (Caps. 1, 6, 7 y 8, resumen y abstract).
- **SV-GDPWM:** se describe como adaptación de la DPWM de Park y Lee (2018), generalizada para centrar el enclavamiento en el máximo de la corriente. La cita de Hava (1998) se reemplazó por Park y Lee (2018).
- **Cap. 6:**
  - Nuevo argumento del tamaño de la tabla: 34 kB frente a 760 kB y 76 TB.
  - Restricciones de ángulos: caja de ±0.6 rad, región de confianza y proyecciones euclidianas alternadas. La barrera logarítmica y la fracción de frontera quedan como complemento, como en el código.
  - Hasta cuatro correcciones de Newton de norma mínima por muestra.
  - Factor de actualización de los pesos limitado a [0.9, 4].
  - Función objetivo sin los factores 1/2.
- **Contribuciones y OE4:** ya no prometen el Hessiano definido positivo (el paper lo sacó). La Proposición sigue en el Cap. 6.
- **Cap. 7:** se quitó el rizado medido sobre 2 kHz (4.75/3.17 A), que el paper ya no reporta.
- **Conclusiones:** tabla de 34 kB frente a 76 TB, y el margen al que un OPP clásico no accede.
- **Otros:** argumento QWS/HWS (QWS reduce a la mitad los ángulos libres) y explicación de la ZVS por el tiempo muerto, como en el paper.

## Respuestas del autor al cuestionario de pendientes

- Portada: titulo traducido del paper, supervisor Javier Pereda, fecha enero 2027, copyright MMXXVII, dedicatoria.
- Agradecimientos escritos (padres, profesor guia, amigos, polola; sin financiamiento).
- Cap. 1: publicaciones derivadas (IEEE TPEL y conferencia SPEC, nombre pendiente).
- Cap. 2-3: confirmados PD-PWM y g_n del LCL ideal; C elegido por reactivos.
- Cap. 4: perdidas del Cap. 7 son trifasicas; asignacion E_on/E_off con i<0 declarada como limitacion; diodos despreciados; parametros de hoja de datos; tabla con E_on, E_off, E_on,0, E_off,0, k(R_G) y P_sw,0 del codigo en tiempo real (pendiente verificar contra el modelo Julia).
- Cap. 5: LUT de 0.83 a 0.91 (Delta M = 0.01), JuMP, justificacion de d = 19.
- Cap. 6: el optimizador ocupa ~30 % del periodo de control.
- Cap. 7: significado del triangulo y el circulo; ahorro con compensacion atribuido al menor rizado.
- Cap. 8: tiempo de ejecucion en la tabla de objetivos; nuevas lineas de trabajo futuro.
- PENDIENTES.md regenerado: 30 pendientes.

## Cap. 1 según los comentarios del lector (P01 a P15) y el informe de avance

- P01–P15: redacción revisada. Se quitaron los dos puntos como conector, se cambió "interfaz" por "convertidores" y se agregó la SHE al hilo de la modulación programada. Se aclaró que el OPP clásico (que solo minimiza la distorsión) es el que ignora las pérdidas. La motivación (1.1) se amplió: el T-Type destaca a baja frecuencia y el NPC a alta; las pérdidas de conmutación se igualan con transiciones de un nivel; las familias de modulación se explican con más detalle; el multipolar se presenta como un medio. También se agregó la corrección del patrón conservando las bajas pérdidas.
- 1.2: párrafo de entrada más largo. El ángulo virtual pasó al punto (ii), que ahora dice que la restricción entera impide usar solvers locales y el tiempo real. Los dispositivos se describen como IGBT e IGCT. El punto (iii) se reordenó según el paper (las LUT inmanejables motivan las alternativas en línea, y Tsekouras trabaja con redes distorsionadas pero no minimiza pérdidas). El enunciado del problema ya no habla del período de control.
- Hipótesis, objetivo general y OE1–OE5 tomados del informe de avance, con su criterio de cumplimiento y referencias a capítulos.
- Cap. 8: el contraste con la hipótesis usa el nuevo criterio, y la tabla de trazabilidad usa los nuevos OE. Cap. 7: se ajustó la referencia a la hipótesis.

## Comentario en el lector: "en la práctica"
- Cap. 1 (contribución 3) y Cap. 6 (peso relativo de pérdidas): se quitó "en la práctica" por ser poco formal.

## Contribuciones (lector P25–P29) y guía de normas UC
- **Contribuciones del Cap. 1:**
  - Ahora son la traducción de las contribuciones del artículo.
  - La primera dice qué tipo de problema resulta (un programa no lineal continuo que se resuelve con rapidez mediante solvers locales), sin detallar el multiarranque ni el solver.
  - Se quitó la frase sobre la estrategia de descomposición.
  - La tercera ya no explica los pesos adaptativos ni el efecto sobre IEEE 519.
- **"Refinamiento" pasa a ser "optimización en tiempo real"** en las contribuciones, el resumen, los metadatos del PDF y un TODO del Cap. 5.
- **Nuevo `docs/GUIA_TESIS_UC.md`:** guía interna con lo que debe ir en cada sección y el formato exigido. Se basa en la guía de normalización de Bibliotecas UC (2025), las normas DIIPEI, las recomendaciones de tesis digitales y los formularios de defensa y autorización.

## "Refina" pasa a "optimizado en línea"
- Todas las formas de "refinar" referidas al RT-OPP se reemplazaron por "optimizar en línea". Los cambios abarcan las abreviaturas, el resumen, el abstract ("optimized online", "real-time optimization") y los Caps. 1, 2, 5, 6 y 7.
- Se mantiene "podría refinarse" en el Cap. 4, porque ahí se habla de mejorar el modelo de pérdidas y no del patrón.

## Guía UC: contenido de las láminas web
- Se agregó `docs/fuentes/guia_web_UC.txt`, la transcripción que hizo el autor de las láminas Genially de la guía de Bibliotecas UC.
- Se incorporaron a `docs/GUIA_TESIS_UC.md` los detalles que aportan las láminas:
  - en la introducción, qué debe cubrir la relevancia;
  - el formato de la portada y de la página de calificaciones;
  - la numeración con guion o con punto;
  - el uso de las notas;
  - los aportes a la disciplina en las conclusiones;
  - el material acompañante.
- El PDF que descargó el autor es idéntico al que ya se había revisado.

## App de revisión: ítems sin alternativas
- La app se caía al abrir un ítem sin `opciones` (por ejemplo, G3 y G4 de la ronda del Cap. 1) y la vista se quedaba en el ítem anterior. Ahora `app.js` completa con listas vacías los campos opcionales (`opciones`, `extras` e `imgs`).

## Ronda 1 con la app: Cap. 1 frente a la guía UC
- **G1:** se eliminó el recuadro "Resultados principales" de la introducción, porque la guía no admite resultados ahí. Los números siguen en el Cap. 8 y en el Resumen.
- **G2:** en la Metodología se agregó la naturaleza del estudio (investigación aplicada, cuantitativa y experimental).
- **G3:** la etapa 4 pasa a llamarse "Montaje experimental y validación" y describe el montaje. No se agregaron referencias a los objetivos específicos, por indicación del autor.
- **G4:** la estructura de la tesis menciona el Anexo B.
- **G5:** sin cambios. Se mantiene el TODO de las referencias de contexto.
- **G6:** *solver* va en cursiva en toda la tesis (30 apariciones).
- **G7:** sin cambios. Todas las figuras finales serán de elaboración propia, así que el título se mantiene abajo y no lleva fuente.
- **G8:** el párrafo inicial menciona los usos posibles de los resultados. Queda pendiente reforzar la relevancia con datos de Chile.

## Ronda 2 con la app: relevancia con datos de Chile
- Al párrafo inicial del Cap. 1 se agregó una frase con datos del sistema eléctrico chileno: la capacidad solar y eólica (casi la mitad de 39,2 GW) y el crecimiento del almacenamiento con baterías (de 1,2 a 3,2 GW en 2025, con 4,6 GW previstos para 2026).
- Fuente: Informe de Monitoreo 2025 del Coordinador Eléctrico Nacional (`CEN2026Monitoreo`, nueva entrada en `Tesis.bib`).

## Ronda 3 con la app: Resumen y Abstract
- **Resumen reescrito** (297 palabras compiladas; antes, 363). Sigue el orden de la guía:
  - contexto y objetivo;
  - método;
  - resultados y conclusión respecto de la hipótesis.
  - La primera frase dice ahora que los convertidores de alta potencia operan a baja frecuencia para limitar sus pérdidas.
  - Se agregaron los 950 Hz por dispositivo.
  - Se quitaron detalles que siguen en el cuerpo: el rizado, los armónicos inyectados, el 6.3 %, los IGCT y los 200 µs.
- **Abstract:** es la traducción del nuevo Resumen.
- **Orden:** el Resumen va antes que el Abstract (`main.tex`).

## Ronda 4 con la app: comentarios del lector sobre el Cap. 1
- **Redacción:**
  - "Inversor fuente de tensión" pasa a ser "inversor".
  - En la frase de Chile se quitó "de alta potencia".
  - En "Esquema propuesto" se eliminaron los dos puntos.
  - "Bornes" se reemplazó por una descripción más clara de la medición de pérdidas.
  - En la estructura se quitó "para no interrumpir la exposición".
- **Motivación:** se citan los trabajos de Tsekouras, Aguilera y Geyer, que ajustan el OPP en tiempo real para redes distorsionadas pero sin considerar las pérdidas.
- **Planteamiento:** el cierre del ítem (iii) se simplificó a que no se ha reportado un OPP multipolar optimizado en línea.
- **Hipótesis:** la hipótesis y su criterio de cumplimiento incluyen ahora la red con distorsión armónica de fondo. El Cap. 8 ya contrasta ese caso.
- **Objetivos:** se agregó un párrafo introductorio y se quitaron las referencias a capítulos de los objetivos específicos.
- **Publicaciones:** se completó el artículo de SPEC 2026 (C. Stappung y J. Pereda, Cartagena).
- **Figura 1.1:** ahora es el esquema de control del autor, tomado del paper y reducido a 300 dpi (`figures/fig_esquema_control.png`), con un pie de una frase.
- **Figura 1.2:**
  - Se redibujó en TikZ (`figures/fig_metodologia.tex` y `.pdf`) con el estilo del esquema de control.
  - Lleva un pie nuevo.
  - La etapa de validación dice solo "Prototipo de 10 kW con red distorsionada".
- **Metodología y alcance:**
  - Se quitó "cuantitativo" y el paréntesis largo.
  - El alcance se reescribió como un párrafo argumentado, con los 17 armónicos optimizados y la razón de d = 19.

## Versión parcial para el profesor (`main_ch1.tex`)
- **`main_ch1.tex`:** sale de `main.tex` y contiene las páginas preliminares, el Capítulo 1 y solo las referencias que cita ese capítulo.
- **`compilar_ch1.sh`:** extrae de `main.aux` las etiquetas de los Capítulos 2 a 8 y de los anexos a `main_ext.aux` y compila. Así, las referencias a otros capítulos muestran su número en vez de "??".

## Ronda 5: propuestas de Claude para el Cap. 2
El autor pidió aplicar todas las propuestas de la ronda antes de leer el capítulo con el lector.
- **Redacción:**
  - Nueva entrada del capítulo, sin imágenes literarias.
  - Se quitaron unos ocho conectores ":".
  - Se eliminaron "interfaz" y "El precio de esa atenuación".
  - Nuevo título para 2.5.1: "Planteamiento como problema de optimización".
  - Se corrigió la redundancia "optimizador en línea… los optimiza en línea".
- **Coherencia con el Cap. 1:**
  - Se acortó la comparación con el NPC, que remite a la Sección 1.1.
  - "NPC con IGCT" pasa a "NPC con dispositivos de silicio, como IGBT e IGCT", también en la Tabla 2.3.
- **Figura 2.1:** el pie indica que en rojo van los interruptores encendidos y el camino de la corriente.
- **Referencias nuevas para los tres TODO del capítulo:**
  - Schweizer y Kolar (2013) para el T-Type;
  - Liserre, Blaabjerg y Hansen (2005) para el filtro LCL;
  - Holmes y Lipo (2003) para PD-PWM.
- **Sin cambios:** el TODO de verificación de la Tabla 2.2 contra el texto de IEEE 519 sigue pendiente.

## Ronda 6: Cap. 2 como estado del arte (aplicada antes de la revisión del autor)
Basada en la review de Zhang, Chen y Xu (IEEE TPEL, 2025) anotada por el autor.
- **Título:** "Fundamentos y Estado del Arte". Se mantienen 2.1 a 2.3 y la síntesis final.
- **2.4 Modulación a baja frecuencia:** motivación (pérdidas y vida útil), portadora, vectorial y discontinua, y programada con su historia (Turnbull 1964, Patel y Hoft 1973, Buja e Indri 1977).
- **Figura 2.3 nueva:** línea de tiempo de la modulación programada (`figures/fig_historia_opp.tex`).
- **2.5 Formulación:** serie de Fourier del patrón; simetrías QWS, HWS y sin simetría con sus ecuaciones; objetivos SHE, SHM/SHC, OPP, modo común, punto neutro y pérdidas; formulación general; patrones multipolares y ángulo virtual.
- **2.6 Métodos de solución (nueva):** numéricos (Newton–Raphson), algebraicos (Chebyshev) y metaheurísticos (penalización), con la Tabla 2.3 comparativa.
- **2.7 En línea:** nueva subsección de control en lazo cerrado (Holtz y Beyer, MP³C, MPC de conjunto finito).
- **Bibliografía:** 16 referencias nuevas tomadas de la lista de la review, sin DOI por ahora.

## Ronda 7: comentarios del lector al Cap. 2 (P01–P38)
- **Texto 2.1–2.3:**
  - La introducción ya no nombra las secciones.
  - "Antiserie" se explica como conexión en serie con polaridades opuestas.
  - La Figura 2.1 indica que corresponde a corriente positiva.
  - Se reescribió la comparación con el NPC y se aclaró que S1 y S4 deben bloquear Vdc aunque conmuten bajo Vdc/2.
  - Se mencionan las menores pérdidas de conmutación y la menor resistencia de conducción del SiC frente al silicio.
  - Se precisó cómo el Cap. 6 considera el rizado del lado del convertidor y por qué importan los armónicos cerca de la resonancia.
  - IEEE 519 pasa de lista a párrafo, sin ";".
- **Figuras y tablas:**
  - Nueva Figura 2.2, una rama NPC y una T-Type con el camino de la corriente en el estado P (`figures/fig_npc_ttype.tex`).
  - La Tabla 2.2 trae ahora todas las filas de razón de cortocircuito de IEEE 519.
  - La línea de tiempo se rehízo con la cita de cada hito. Pérdidas acotadas pasa a 2023 (Koukoula y cols.) y el cálculo en línea con red distorsionada a 2024 (Tsekouras y cols.).
- **Texto 2.4–2.5:**
  - Se amplió la introducción de la modulación.
  - Se precisó la regla de m_f impar y múltiplo de tres.
  - Se explicó la inyección de sexto armónico y por qué m_f = 57 y 81 son los menores valores que cumplen.
  - SV-GDPWM pasa a llamarse H6-GDPWM en toda la tesis.
  - Turnbull sin el año repetido.
  - K y N pasan a d, 2d y 4d.
  - El SHC se ejemplifica como filtro activo, con un TODO de referencia.
  - Se agregó que no se encontraron trabajos con las pérdidas como función objetivo.
- **Ángulo virtual:** la Sección 2.5.4 trae la definición y la demostración de la eliminación de Δu_i. El Cap. 3 remite a ella.
- **Lector:**
  - Las ecuaciones se muestran con KaTeX y las tablas como imagen.
  - Los títulos de `\paragraph` aparecen en negrita y las listas `description` se separan por ítem.
  - Las citas usan "y cols.".
- **Figura 2.3:** se reemplazó la figura ilustrativa por el espectro simulado del paper (`fig_tdd_b.png`, la misma del Cap. 7), con su texto y pie actualizados. En la leyenda de la imagen, SV-GDPWM pasa a H6-GDPWM.

## Ronda 8: comentarios del lector al Cap. 2 (P22–P55)
- **Línea de tiempo:** el último hito en línea pasa a 2026, el ajuste por programación cuadrática de Tsekouras y cols.
- **2.7:**
  - Se agregó por qué no es viable almacenar patrones para toda distorsión: 760 kB frente a unos 76 TB, con las cifras del paper.
  - La subsección de control en lazo cerrado se redujo a un párrafo que la sitúa fuera del alcance de la tesis.
  - Se quitaron las subsecciones de 2.7.
  - Las redes neuronales mencionan el ajuste posterior por SQP de Ibáñez-Hidalgo y cols. (2024).
- **SHC como filtro activo:** se cita a Ibáñez-Hidalgo y cols. (2024, TPEL y OJIES). La nueva referencia OJIES cierra el TODO.
- **Síntesis:** se quitó "y no solo una restricción".
- **Penalización de los metaheurísticos:** la suma usa K en lugar de N.
- **Araus y cols. (2026, TPEL):** nueva referencia, compartida por el autor. Se cita en el Cap. 2 (redes neuronales, crecimiento exponencial de la tabla y la Tabla 2.4) y en el Cap. 1 (tamaño de las tablas y redes neuronales).

## Ronda 9: revisión del Cap. 3 con la guía y el estilo del autor
- **Introducción:** se conecta con el Cap. 2 (el ángulo virtual aún deja una restricción entera de nivel), sin referencias a secciones y sin el arranque literario.
- **Sin repetir el Cap. 2:**
  - La notación del patrón y las simetrías remiten a las Secciones 2.5 y 2.5.2.
  - Se quitó la subsección "Formulación con variables enteras".
  - Los coeficientes en ángulos reales se identifican con (2.6).
- **Coherencia:** "onda completa" pasa a "sin simetría", con 4d ángulos en la Tabla 3.1.
- **Estilo:** se eliminaron los conectores ":" y ";" del texto, de los pies de figura, de la lista del conjunto factible y de la síntesis. La separación de γ_d y γ_{d+1} respecto de π se menciona una sola vez.
- **Lector:** ahora admite varios capítulos en un mismo artifact (`combinar.py` y `--prefijo`), con capítulos plegables en el índice.

## Ronda 10: comentarios del autor al Cap. 3 en el lector (P01–P28)
- **Introducción:** ya no parte recordando el Cap. 2.
- **3.1:** se quitó la definición de Δu_i con u(α⁺) y los dos párrafos se fundieron en uno.
- **3.2:** los tres argumentos de la simetría pasan de lista a párrafo. En la Tabla 3.1 se quitó la fila "Elección de esta tesis" y se destacó la columna HWS.
- **Ángulo virtual:**
  - La Figura 3.1 se rehízo con el patrón de un período, sin líneas cruzadas.
  - El texto agrega que los γ_i son los ascensos del período completo.
  - "Como se demostró" pasa a "Con el ángulo virtual, y como se mostró".
  - Se quitó la frase sobre solvers basados en gradiente.
- **Índice de modulación:** se quitó el rango [0, 4/π].
- **Desigualdades de nivel:**
  - El ejemplo de la Figura 3.2 se explica completo.
  - La figura se rehízo en estilo MATLAB y con un pie más breve.
  - Se quitó la frase sobre la igualdad en (3.9).
- **Figura 3.3:** se rehízo en PDF, con el eje en español y un pie breve.
- **LCL y TDD:** se quitaron la frase sobre las ganancias de los órdenes 19 y 23 y la de amplitudes frente a valores eficaces.
- **Figuras:** el script que las genera queda en `figures/fuentes/figs_cap3.py`.
- **Lector:** las unidades `\SI` dentro de las fórmulas se muestran y se leen bien.
- **Figura 3.1, segunda versión:** vuelve a la idea del paso del eje α al eje γ, ahora con el patrón del semiciclo encima. Los descensos llegan por carriles que no se cruzan y la regla del ángulo virtual va en un recuadro. El texto y el pie vuelven a describir la correspondencia de un semiciclo. El script queda en `figures/fuentes/fig_angulo_virtual.py`.

## Ronda 11: revisión del Cap. 4 con la guía y el estilo del autor
- **Introducción:** sin la pregunta inicial y sin referencias a secciones.
- **Estilo:**
  - Se eliminaron los ":" y ";" del texto.
  - Las listas de regularidad y de supuestos pasan a párrafos.
  - "Refinarse" se cambió por "corregirse" y se quitó "energía por radián".
- **Contenido nuevo:**
  - Se agrega que E_on es unas veinte veces E_off, de modo que la ubicación de los ascensos domina el costo de conmutación.
  - Nuevo párrafo con el balance entre ahorro de conducción y costo de conmutación de un pulso.
- **Figuras** (estilo MATLAB y circuitikz, en castellano, a partir de las láminas del autor):
  - 4.1: conducción por dispositivo y ahorro |t_i| de cada pulso.
  - 4.2: secuencia P→O con ZVS.
  - 4.3: corriente conmutada en cada ascenso y descenso.
  - 4.4: ahorro frente a costo en vatios según la posición del pulso.
- **Fuentes de las figuras:** `figures/fuentes/fig_cap4_dispositivos.py`, `figures/fuentes/fig_perdidas_cap4.py` y `figures/fig_zvs.tex`.

## Ronda 12: comentarios del autor al Cap. 4 en el lector (P01–P14, hasta 4.2.5)
- **Introducción:** se quitaron "a posteriori", la discusión de regularidad y las menciones al Cap. 7.
- **4.2.2:** pasa a llamarse "Pérdida media de conducción". El problema de S2 y S3 se explica con los límites concretos de tres tramos de la Figura 4.1.
- **Figuras** (patrón d = 5 de la Figura 3.3):
  - 4.1: patrón, dispositivos que conducen y potencia.
  - 4.2 (nueva): descomposición paso a paso.
- **4.2.3:** el primer paso se presenta como una constante para el optimizador.
- **4.2.4 (nueva):** separa el modelo fuera de línea (regla de Simpson, recuperada de la primera versión del paper) del modelo en línea (primitiva exacta). Los Caps. 5 y 6 citan la expresión que corresponde.
- **Valores del caso de estudio:** los 4.4 W pasan al Cap. 7.
- **4.4:** se ajustó el texto para que no hable de regularidad y sea coherente con la nueva 4.2.4.

## Ronda 13: pérdidas al cuadrado en el Cap. 6 (pregunta del profesor)
- **Conducción:** se explica por qué se usa t_i². El valor absoluto se maximiza, y tratarlo de forma exacta exigiría variables enteras. El cuadrado es derivable y no las necesita.
- **Conmutación:** se aclara que el valor absoluto permanece dentro de e_i y que el cuadrado solo atenúa su quiebre.
- **Función objetivo:** se declara que el cuadrado es una elección, con su alternativa (signos fijos) y sus costos (condición sobre λ_u y cambio de peso relativo).
- **Peso relativo:** "varios órdenes de magnitud" pasa a "entre seis y siete", con su causa.
- **Separación mínima:** actúa entre transiciones del mismo sentido y no evita los pulsos de ancho nulo (Caps. 3 y 6), como en el código en tiempo real.

## Ronda 14: resto de comentarios al Cap. 4 (P06–P41) y revisión del Cap. 5
- **Cap. 4, texto:**
  - Se quitaron el porcentaje de Simpson, "ejemplo ilustrativo", los adelantos al Cap. 7, los casos puntuales de derivabilidad y el quinto supuesto.
  - Los supuestos quedan en cuatro frases breves.
  - Las energías se explican con la energía a corriente nula y la pendiente, sin los factores de corrección por R_G.
- **Cap. 4, figuras y tablas:**
  - 4.2: la descomposición es una resta, a − b = c.
  - 4.3: ZVS rehecha con los tres circuitos (se probó una versión con formas de onda y el autor prefirió la original), redibujada con los mismos símbolos y trazos de la Figura 2.1.
  - 4.4: dos familias de conmutaciones, ascensos y descensos.
  - 4.5 (nueva): energías de la hoja de datos y recta del modelo.
  - Se eliminó la figura de ahorro frente a costo.
  - Tabla 4.1 rehecha por ascensos y descensos, con color.
- **Corrección de circuitos:** en las Figuras 2.2 y 4.3, S2 y S3 estaban invertidos. Quedan en drenador común, como en la Figura 2.1 y en el módulo.
- **Cap. 5, texto:** introducción sin pregunta ni secciones, estilo del autor, etapas en párrafos y esquema en lugar de la Tabla 5.1. Rango de M unificado en 0.83–0.91. Referencias de Julia, JuMP e Ipopt.
- **Cap. 5, figuras:** rehechas en castellano con los ángulos reales, extraídos de la figura vectorial del paper. Nueva figura con el espectro del patrón de la tabla.
- **TDD fuera de línea:** los ángulos de la tabla dan 4.00 %, no 5 %. Se corrigió en los Caps. 5, 6 y 7. El autor confirmó que impuso 4 % para dejar margen. También se ajustaron los Caps. 1 y 8 y se rehízo la figura del margen armónico del Cap. 7.
- **Lector:** los ángulos en grados (`\ang`) se muestran y se leen bien. La opción `--reusar` copia el audio de los párrafos que no cambiaron.
- **Tabla 4.2:** queda con las energías que indicó el autor, E_on = 0.158 + 0.0413·|i| mJ y E_off = 0.0234·|i| mJ (22 Ω, 375 V), que son las de la Figura 7.1. Se ajustaron el texto, la Figura 4.4 y P_sw,0 (0.30 W por rama).

## Ronda 15: figuras del Cap. 5
- **Figuras 5.2 a 5.5:** estilo de revista, como la figura de MATLAB del paper (marcas menores, grilla punteada, relleno tenue con borde, leyenda sobre el eje). Se dibujan al ancho del texto, con las letras a tamaño real y los márgenes alineados. El estilo queda en `estilo.py` (`revista`, `ejes`, `leyenda`).
- **Figura 5.1:** rediseñada. Cada etapa muestra su objetivo, su punto de partida y su resultado, y la tabla se dibuja con sus nodos (9 valores de M por 25 de φ). Los tiempos por arranque y por patrón pasan al texto.
- **Grosor de las líneas (Cap. 5):** solo dos grosores en todas las gráficas, uno para ejes y datos y otro para marcas menores, cotas y grilla. El límite de IEEE 519 va sobre las barras. Puntos más pequeños en la Figura 5.5.
- **Lector:** las figuras y tablas se convierten con `pdftocairo` a 260 ppp. El método anterior ajustaba las líneas a píxeles enteros y les cambiaba el grosor.

## Ronda 16: comentarios al Cap. 5 y revisión del Cap. 6
- **Cap. 5:**
  - La continuidad de la tabla queda resumida al final de 5.1.2. La tabla resultante y la frase sobre los 440 arranques se integran en 5.2.1.
  - Nuevos títulos: "Cálculo de la tabla de patrones" y "Solución en tres etapas".
  - Citas verificadas: Julia (SIAM Review, 2017) e Ipopt (Mathematical Programming, 2006) son reales, igual que JuMP (SIAM Review, 2017), que el autor confirmó haber usado.
  - Espectro con barras delgadas, y escalones del límite entre órdenes.
- **Cap. 6, texto:** reescrito en el estilo del autor. Introducción sin secciones ni resultados del Cap. 7, títulos más concretos y frases más cortas.
- **Cap. 6, datos tomados del código en tiempo real:**
  - Radio de la región de confianza: 0.0075 rad dentro de norma y 0.05 rad fuera.
  - Criterios de reinicialización: histéresis de 10 %, 16 períodos de control y 100 iteraciones sin mejorar un 5 %.
  - La semilla alterna con las dos celdas siguientes en φ, no con las adyacentes.
  - El peso del rizado lleva el factor V_dc/2, que faltaba.
- **Cap. 6, figuras:** 6.1 (iteraciones y reparto en cinco períodos) y 6.3 (pesos) rehechas. Nueva 6.2 con el efecto del cuadrado en las pérdidas.
- **Algoritmo 1:** palabras clave en castellano (repetir, si, entonces, fin).
- **Lector:** muestra proposiciones, demostraciones y algoritmos, resuelve las referencias dentro de las tablas y lee con palabras los símbolos y operadores de las fórmulas.

## Ronda 17: comentarios al Cap. 6
- **Texto más corto:** salen la demostración del Hessiano (queda solo la condición λ_u > 2λ_ℓc), la sección del peso relativo de las pérdidas, la tabla de términos, la figura del cuadrado, la región de confianza, la barrera y la analogía con Lagrange.
- **Explicaciones más simples:** igualdad de la fundamental (sin anexo), uso del cuadrado y referencia armónica a través del filtro LCL.
- **Notación:** se quitan w_TDD (siempre 1) y el signo σ_i. Las matrices de conmutación se escriben con las derivadas de e_i.
- **Tablas:** la 6.1 agrega las pérdidas de conmutación. La de parámetros queda con los seis pesos y márgenes que no aparecen antes.
- **Anexo A:** queda solo con los coeficientes de Fourier. Se ajustaron los Caps. 7 y 8 y las abreviaturas.
- **Notas para la defensa:** todo lo retirado se conserva en `docs/defensa/NOTAS_CAP6.md`.
- **Cap. 8:** se quita la mención a la ponderación de la conmutación en línea, en la tabla de aportes, en las limitaciones y en el trabajo futuro. La respuesta queda en las notas para la defensa.

## Ronda 18: revisión del Cap. 7
- **Texto:** reescrito en el estilo del autor y más corto. Quedan ocho secciones, sin referencias en la introducción y sin repetir en tablas lo que dice el texto.
- **Cumplimiento armónico:** la explicación se basa ahora en los límites individuales, que el RT-OPP ocupa hasta cerca del 90 %, y no en el margen de TDD.
- **Figuras:** todas rehechas en castellano, con H6-GDPWM y al ancho del texto. Los mapas de pérdidas salen de los SVG del paper, y la TDD y los espectros se midieron sobre sus imágenes. Las ondas del ensayo de compensación son las originales, con ejes nuevos.
- **Se retiran:** las tablas de estrategias y de compensación, y las figuras de desviación promedio, ahorro por punto y margen armónico. La comparación punto a punto entre modelo y medición pasa del Anexo B al Cap. 7.
- **Cap. 2:** la Figura 2.3 usa el mismo espectro redibujado.
- **Notas para la defensa:** `docs/defensa/NOTAS_CAP7.md`.

## Ronda 19: comentarios al Cap. 7
- **Pérdidas y corriente:** la dependencia con I_q se explica con la corriente reactiva del condensador del filtro (4.7 A), que se suma o se resta a la de red.
- **Espectros:** se indica qué armónico está más cerca de su límite en cada modulación (del 23 al 49 en el RT-OPP, el 19 en PWM y H6-GDPWM).
- **Mediciones:** se menciona el noveno punto medido y que los puntos con I_d negativo son un reflejo. Se dan promedios y máximos.
- **Modelo y medición:** la sección se plantea como comparación, con un offset por modulación y sus causas.
- **Figuras:** 7.4 con líneas finas y sin textos cruzados. 7.5 y 7.6 con los paneles originales del paper y rótulos en castellano.
- **Redacción:** "RMS" en lugar de "eficaz", descripción de H6-GDPWM y ensayo de compensación.
- **Cap. 8:** la TDD en régimen se expresa como "a lo sumo 2 %" en lugar de "un tercio del límite".

## Ronda 20: revisión del Cap. 8
- **Estructura:** hipótesis y objetivos, aportes, limitaciones y trabajo futuro (antes en secciones separadas) y conclusión general. Se elimina la síntesis del trabajo, porque las conclusiones no deben resumir la tesis.
- **Tablas:** queda solo la de cumplimiento de objetivos, más simple. Se retira la de contribuciones y las listas pasan a párrafos.
- **Contenido:** la hipótesis se confirma con las mediciones. El ahorro se explica con los límites individuales y no con el margen de TDD.
- **Cap. 7:** el ensayo principal de compensación indica el quinto y el séptimo armónico frente a su límite. En el segundo ensayo se retiran las corrientes en ampere.
- **Cap. 1:** se ajusta la descripción del Cap. 7 y del Anexo A en la estructura de la tesis.

## Ronda 21: formas de onda y punto medio
- **Cap. 7:** nueva sección "Formas de onda en el prototipo", con una figura de tres columnas (RT-OPP, PWM y H6-GDPWM) y la oscilación del punto medio en cada una.
- **Datos:** RT-OPP y H6-GDPWM salen de los CSV del osciloscopio. En PWM, la tensión del convertidor es del CSV, la del punto medio se obtiene de ella y las demás se leyeron de la captura.
- **Cap. 3:** los condensadores del enlace de continua (600 µF) se agregan a la tabla de parámetros.
- **Cap. 8:** corrección del OPP en una red real, punto medio como trabajo futuro y casos donde el esquema conviene más.
- **Figura 7.2:** un color por señal y una escala más amplia, de 325 a 425 V, en la tensión del punto medio.
- **Punto medio:** se agrega la operación trifásica como razón de la baja oscilación (Caps. 7 y 8).

## Ronda 22: revisión visual
- **Figuras 7.5 a 7.7:** mapas de pérdidas más grandes. La 7.5 ocupa una página, con una modulación por fila, y las 7.6 y 7.7 usan todo el ancho.
- **Espacios vacíos:** las figuras y tablas quedan cerca del texto que las cita, los párrafos ya no se estiran y se eliminaron las páginas con solo un recuadro o pocas líneas. La tesis baja de 113 a 110 páginas.
- **Cap. 4:** título más corto, "Pérdidas del T-Type en función de los ángulos", para que quepa en una línea.
- **Textos:** recortes menores en los Caps. 1, 2, 3, 4 y 7, sin cambios de contenido.
- **Anexo A:** las ecuaciones ya no se salen del margen. **Anexo B:** la tabla queda junto al texto.

## Ronda 23: figuras hechas en MATLAB
- **Figuras 7.5, 7.6, 7.7 y 7.9:** generadas en MATLAB con los datos originales. Reemplazan a las versiones anteriores, con los mismos valores.
- **Cap. 2:** límite de los armónicos pares actualizado a la edición 2022 de IEEE 519 (la mitad del valor de su rango hasta el orden 6). Falta confirmarlo con el texto de la norma.
- **Figuras 3.4, 5.4 y 7.8:** también generadas en MATLAB. La 3.4 incluye la curva continua con la resonancia y la 5.4 muestra los órdenes sobre 50.
- **Cap. 5:** son diez los armónicos que quedan en su límite, desde el orden 23, según la tabla original.

## Ronda 24: cierre de pendientes
- **Portada:** nombre completo, correo UC y comisión.
- **Cap. 2:** límites confirmados con el texto de IEEE 519-2022. La primera columna parte en el orden 2, y se agrega que la norma asigna la primera fila a las instalaciones de generación.
- **Cap. 6:** modelo del observador de Kalman, según el código del autor.
- **Cap. 7:** se describe la medición de las pérdidas, con el analizador y la compensación de fase de las sondas de corriente.
- **Notas opcionales:** eliminadas por decisión del autor. La validación en PLECS va en la presentación, no en la tesis.

## Ronda 25: diseño de las placas
- **Cap. 7:** sección nueva sobre las placas del prototipo, con tres figuras hechas a partir de las vistas de Altium.
- **Cap. 5:** valor del límite de continuidad de los ángulos, 0.002 rad por cada paso de 0.001 en M.
- **Comentarios del autor sobre la sección de placas:** nombres de las placas, texto más corto, montaje a presión de los módulos y las cuatro capas de cobre de la placa del conversor.

## Ronda 26: comentarios del profesor guía
- **Objetivos:** objetivo específico nuevo sobre el optimizador en línea y la compensación de armónicos de red. Pasan de cinco a seis, y se ajustan el objetivo general, las contribuciones y la tabla de cumplimiento del Cap. 8.
- **Hipótesis:** más específica. Nombra el tipo de inversor y las modulaciones con que se compara.
- **Diagramación:** Tabla 2.2 ajustada al ancho del texto y pie de página de la 84 sin superposición. Revisadas las 115 páginas.
- **Citas:** "et al." desde la primera cita con tres o más autores (norma DIIPEI). Se completan los autores de Yang (2019), Buccella (2023) e Ibanez-Hidalgo (2024b), las siglas de los congresos quedan en mayúsculas y se corrige el símbolo de ohm en la hoja de datos de Wolfspeed.
- **Cita de David et al. (2022):** se quita de los Caps. 1 y 2. Las frases quedan iguales, sin cita.
- **Recuadros:** se quitan los ocho recuadros azules. El texto queda igual, como párrafo normal.
