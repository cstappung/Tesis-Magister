# Pendientes (TODO) de la tesis

Generado automaticamente desde los comentarios `% TODO` y `\todo{}` del codigo LaTeX.

## main.tex

- [main.tex:126](main.tex#L126) fecha del manuscrito
- [main.tex:129](main.tex#L129) confirmar titulo definitivo con el profesor supervisor
- [main.tex:132](main.tex#L132) nombre completo del autor
- [main.tex:139](main.tex#L139) correo institucional
- [main.tex:144](main.tex#L144) completar profesor supervisor, comision, invitado y representante de Postgrado
- [main.tex:150](main.tex#L150) mes y a\~no de entrega
- [main.tex:153](main.tex#L153) dedicatoria (opcional)

## capitulos/agradecimientos.tex

- [capitulos/agradecimientos.tex:1](capitulos/agradecimientos.tex#L1) escribir los agradecimientos (familia, companeros de laboratorio, profesor supervisor) y, obligatoriamente, el financiamiento (beca ANID, proyecto FONDECYT/FONDEF u otro, con su numero).

## capitulos/apendiceA.tex

- [capitulos/apendiceA.tex:51](capitulos/apendiceA.tex#L51) si se desea, agregar aqui la forma exacta de la correccion de Newton de la fundamental aplicada en cada muestra y la factorizacion empleada (Cholesky u otra) en la implementacion en el OP4510.

## capitulos/cap1_introduccion.tex

- [capitulos/cap1_introduccion.tex:5](capitulos/cap1_introduccion.tex#L5) agregar referencias de contexto sobre la penetracion de convertidores conectados a la red (no estan en el paper base).
- [capitulos/cap1_introduccion.tex:56](capitulos/cap1_introduccion.tex#L56) validar la redaccion de la hipotesis con el profesor supervisor; se formulo a partir de las contribuciones y resultados del paper.
- [capitulos/cap1_introduccion.tex:104](capitulos/cap1_introduccion.tex#L104) indicar aqui la(s) publicacion(es) derivadas de la tesis (revista, estado de envio, coautores) una vez definidas.

## capitulos/cap2_fundamentos.tex

- [capitulos/cap2_fundamentos.tex:11](capitulos/cap2_fundamentos.tex#L11) agregar referencia general sobre la topologia T-Type (no esta en el paper base).
- [capitulos/cap2_fundamentos.tex:46](capitulos/cap2_fundamentos.tex#L46) agregar referencia general de dise\~no de filtros LCL (no esta en el paper base).
- [capitulos/cap2_fundamentos.tex:66](capitulos/cap2_fundamentos.tex#L66) verificar los valores de la Tabla y la regla de 25 % para pares con el texto de IEEE Std 519-2022 (Tabla 2, V <= 69 kV); los valores impares coinciden con la escalera de la Fig. 6(b) del paper.
- [capitulos/cap2_fundamentos.tex:100](capitulos/cap2_fundamentos.tex#L100) referencia general sobre PD-PWM y elecci\'on de m_f (no esta en el paper base).
- [capitulos/cap2_fundamentos.tex:102](capitulos/cap2_fundamentos.tex#L102) confirmar que la portadora de referencia es PD (y no POD) tanto en la simulacion como en la OPAL-RT.
- [capitulos/cap2_fundamentos.tex:156](capitulos/cap2_fundamentos.tex#L156) ampliar la revision con trabajos adicionales (por ejemplo, de los ultimos dos a\~nos) si el comite lo solicita; el paper base cita 30 referencias.

## capitulos/cap3_formulacion.tex

- [capitulos/cap3_formulacion.tex:183](capitulos/cap3_formulacion.tex#L183) confirmar que g_n usado en la optimizacion coincide con este modelo ideal (sin resistencias ni impedancia de red); si no, regenerar la figura con el modelo usado.
- [capitulos/cap3_formulacion.tex:185](capitulos/cap3_formulacion.tex#L185) si se dispone del procedimiento de dise\~no del LCL (por ejemplo, el criterio de rizado usado para fijar C), incluirlo aqui o en un apendice.

## capitulos/cap4_perdidas.tex

- [capitulos/cap4_perdidas.tex:8](capitulos/cap4_perdidas.tex#L8) confirmar que las cifras del Cap. 7 (6.8, 12.7 W, etc.) son trifasicas, es decir, 3 veces el modelo por rama.
- [capitulos/cap4_perdidas.tex:78](capitulos/cap4_perdidas.tex#L78) verificar que r_ds,on = 11 mOhm corresponde al valor de hoja de datos del CHB011M12GM4T (a la temperatura de juntura considerada).
- [capitulos/cap4_perdidas.tex:125](capitulos/cap4_perdidas.tex#L125) [revisar con el autor] para i<0 la transicion ascendente es un APAGADO del dispositivo complementario (S3 en 0->P) y no un encendido; el modelo asigna E_on a todo evento ascendente. Confirmar que es la intencion (o que E_on y E_off se promedian) y, si corresponde, explicitarlo aqui.
- [capitulos/cap4_perdidas.tex:151](capitulos/cap4_perdidas.tex#L151) incluir los valores numericos de E_on,0, E_off,0, E_on y E_off ajustados de la hoja de datos a V_dc/2 y R_G = 22 Ohm, una figura del ajuste y el metodo de correccion por R_G (escalar solo la parte dependiente de R_G, no la capacitiva).
- [capitulos/cap4_perdidas.tex:167](capitulos/cap4_perdidas.tex#L167) indicar como se trato en Ipopt la no diferenciabilidad de |sin| en el cruce por cero (suavizado u otro); no esta en el paper.
- [capitulos/cap4_perdidas.tex:181](capitulos/cap4_perdidas.tex#L181) confirmar este supuesto (el paper no lo menciona explicitamente).
- [capitulos/cap4_perdidas.tex:183](capitulos/cap4_perdidas.tex#L183) confirmar con la hoja de datos del CHB011M12GM4T.

## capitulos/cap5_offline.tex

- [capitulos/cap5_offline.tex:35](capitulos/cap5_offline.tex#L35) indicar los valores de Delta M y Delta gamma_max utilizados.
- [capitulos/cap5_offline.tex:55](capitulos/cap5_offline.tex#L55) agregar referencias de Julia, JuMP (si se uso) e Ipopt, y la version empleada.
- [capitulos/cap5_offline.tex:91](capitulos/cap5_offline.tex#L91) la Fig. 5(d) del paper muestra M hasta 0.91; confirmar el rango exacto de la LUT (0.83--0.90 o 0.83--0.91) y el paso Delta M.
- [capitulos/cap5_offline.tex:93](capitulos/cap5_offline.tex#L93) si se dispone, comparar con el tiempo de una formulacion entera mixta; justificar tambien la eleccion d = 19 (p. ej., menor d con solucion factible en el rango de la tabla).
- [capitulos/cap5_offline.tex:97](capitulos/cap5_offline.tex#L97) agregar el espectro o la TDD simulada del OPP de la tabla antes del refinamiento, que respalde que queda en el limite de 5%.
- [capitulos/cap5_offline.tex:145](capitulos/cap5_offline.tex#L145) la figura muestra M hasta 0.91; confirmar el rango exacto de la LUT.

## capitulos/cap6_tiemporeal.tex

- [capitulos/cap6_tiemporeal.tex:20](capitulos/cap6_tiemporeal.tex#L20) describir el modelo de estado del observador (oscilador por arm\'onico), sus matrices de covarianza y su sintonizaci\'on.
- [capitulos/cap6_tiemporeal.tex:38](capitulos/cap6_tiemporeal.tex#L38) indicar el tiempo de ejecucion medido por iteracion en el OP4510 y la ocupacion del periodo de control.
- [capitulos/cap6_tiemporeal.tex:113](capitulos/cap6_tiemporeal.tex#L113) precisar la normalizacion de g_c,n (a diferencia de q_n, este peso no lleva el factor V_dc/2).
- [capitulos/cap6_tiemporeal.tex:228](capitulos/cap6_tiemporeal.tex#L228) indicar el numero de correcciones de Newton por muestra.
- [capitulos/cap6_tiemporeal.tex:240](capitulos/cap6_tiemporeal.tex#L240) incluir el conteo de operaciones o el tiempo medido por etapa del Algoritmo 1.
- [capitulos/cap6_tiemporeal.tex:265](capitulos/cap6_tiemporeal.tex#L265) indicar la cota del factor de actualizacion.
- [capitulos/cap6_tiemporeal.tex:267](capitulos/cap6_tiemporeal.tex#L267) agregar una referencia de optimizacion para las condiciones KKT y para los metodos de penalizacion adaptativa.
- [capitulos/cap6_tiemporeal.tex:272](capitulos/cap6_tiemporeal.tex#L272) indicar si la correccion de Newton de la fundamental por muestra respeta tambien el poliedro (p. ej., con la misma fraccion de frontera).
- [capitulos/cap6_tiemporeal.tex:273](capitulos/cap6_tiemporeal.tex#L273) indicar el ancho de la caja en torno a la semilla y el radio de la region de confianza.
- [capitulos/cap6_tiemporeal.tex:279](capitulos/cap6_tiemporeal.tex#L279) indicar los umbrales y contadores usados en cada criterio.
- [capitulos/cap6_tiemporeal.tex:280](capitulos/cap6_tiemporeal.tex#L280) cuantificar la frecuencia de reinicializaciones en operacion y la magnitud del transitorio.

## capitulos/cap7_resultados.tex

- [capitulos/cap7_resultados.tex:39](capitulos/cap7_resultados.tex#L39) describir la configuracion del PW6001 (ancho de banda, ventana de integracion, sensores de corriente) y estimar la incertidumbre de la medicion diferencial de perdidas.
- [capitulos/cap7_resultados.tex:64](capitulos/cap7_resultados.tex#L64) justificar la eleccion d = 19 para el OPP con el mismo criterio (p. ej., menor d con solucion factible del problema fuera de linea en el rango de la tabla).
- [capitulos/cap7_resultados.tex:67](capitulos/cap7_resultados.tex#L67) si se dispone, agregar el espectro medido de PWM y SV-GDPWM en el prototipo para respaldar la igualdad de cumplimiento.
- [capitulos/cap7_resultados.tex:108](capitulos/cap7_resultados.tex#L108) indicar el significado del triangulo y del circulo de la figura (no se explica en el paper).
- [capitulos/cap7_resultados.tex:119](capitulos/cap7_resultados.tex#L119) cuantificar P_sw,0 frente a la parte dependiente de la corriente.
- [capitulos/cap7_resultados.tex:135](capitulos/cap7_resultados.tex#L135) confirmar el significado de los circulos punteados en I_d < 0 de las Figs. 8-9 del paper.
- [capitulos/cap7_resultados.tex:186](capitulos/cap7_resultados.tex#L186) comentar por que la razon medida (1.5) queda bajo el rango simulado (1.6-2.3): banda de medicion (> 2 kHz), RT-OPP frente a OPP, u otra causa.
- [capitulos/cap7_resultados.tex:202](capitulos/cap7_resultados.tex#L202) cuantificar la incertidumbre de la medicion diferencial de perdidas; con ahorros medidos de 0.5 W en baja carga, condiciona la afirmacion de menores perdidas en todos los puntos.
- [capitulos/cap7_resultados.tex:218](capitulos/cap7_resultados.tex#L218) si se dispone, agregar trazas de convergencia del optimizador (TDD, pesos kappa_n y perdidas modeladas por iteracion) y evidencia de reinicializaciones.
- [capitulos/cap7_resultados.tex:235](capitulos/cap7_resultados.tex#L235) confirmar esta explicacion (por ejemplo, con la corriente eficaz medida con y sin compensacion) y estimar la incertidumbre de la diferencia de 0.83 W.
- [capitulos/cap7_resultados.tex:281](capitulos/cap7_resultados.tex#L281) si se dispone de resultados adicionales (por ejemplo, transitorios ante escalones de referencia de potencia, cambio de celda de phi con reinicializacion, o tiempo de ejecucion del optimizador), agregarlos aqui; no estan en el paper.

## capitulos/cap8_conclusiones.tex

- [capitulos/cap8_conclusiones.tex:71](capitulos/cap8_conclusiones.tex#L71) agregar en la fila 4 el tiempo de ejecucion medido en el OP4510 cuando se disponga.
- [capitulos/cap8_conclusiones.tex:104](capitulos/cap8_conclusiones.tex#L104) agregar otras lineas de trabajo futuro que el autor considere (por ejemplo, extension a mas niveles o a otras topologias, restricciones termicas, continuidad de la tabla en phi, validacion a mayor potencia). No estan en el paper.
