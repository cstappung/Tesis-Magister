# Pendientes (TODO) de la tesis

Generado automaticamente desde los comentarios `% TODO` del codigo LaTeX.
Total: 28 pendientes.


## main.tex

- [main.tex:142](main.tex#L142) nombre completo del autor
- [main.tex:149](main.tex#L149) correo institucional
- [main.tex:154](main.tex#L154) completar comision, invitado y representante de Postgrado

## capitulos/apendiceA.tex

- [capitulos/apendiceA.tex:51](capitulos/apendiceA.tex#L51) si se desea, agregar aqui la forma exacta de la correccion de Newton de la fundamental aplicada en cada muestra y la factorizacion empleada (Cholesky u otra) en la implementacion en el OP4510.

## capitulos/cap1_introduccion.tex

- [capitulos/cap1_introduccion.tex:5](capitulos/cap1_introduccion.tex#L5) agregar referencias de contexto sobre la penetracion de convertidores conectados a la red (no estan en el paper base).
- [capitulos/cap1_introduccion.tex:102](capitulos/cap1_introduccion.tex#L102) indicar el estado de envio del articulo de revista y los coautores.

## capitulos/cap2_fundamentos.tex

- [capitulos/cap2_fundamentos.tex:68](capitulos/cap2_fundamentos.tex#L68) verificar los valores de la Tabla y la regla de 25 % para pares con el texto de IEEE Std 519-2022 (Tabla 2, V <= 69 kV); los valores impares coinciden con la escalera de la Fig. 6(b) del paper.
- [capitulos/cap2_fundamentos.tex:318](capitulos/cap2_fundamentos.tex#L318) ampliar la revision con trabajos adicionales (por ejemplo, de los ultimos dos a\~nos) si el comite lo solicita; el paper base cita 30 referencias.

## capitulos/cap4_perdidas.tex

- [capitulos/cap4_perdidas.tex:188](capitulos/cap4_perdidas.tex#L188) [verificar] los valores de la tabla no se reproducen con la hoja de datos Rev. 3. (1) El codigo multiplica por 18.8 (on) y 17.9 (off) para pasar de R_G = 0 a 22 ohm con un ajuste cuadratico, pero la Fig. 15 de la hoja de datos solo llega a 10 ohm y ahi da factores de 9.4 y 11.8 (el ajuste da 11.4 y 9.3). (2) La hoja de datos no entrega energias bajo 20 A. (3) Con esta tabla la conmutacion trifasica nominal seria de unos 16 W, frente a los ~3 W de la Fig. 7.1(e).
- [capitulos/cap4_perdidas.tex:193](capitulos/cap4_perdidas.tex#L193) [verificar] los valores de E y P_sw,0 de la tabla son los del codigo en tiempo real (RTOPP_D19_simple_rip.m). P_sw,0 = 3.84 W por rama no es compatible con las perdidas de conmutacion de ~3 W trifasicas de la Fig. 7.1(e); confirmar contra el modelo usado en Julia para la LUT y las figuras. Opcional: figura del ajuste.

## capitulos/cap5_offline.tex

- [capitulos/cap5_offline.tex:33](capitulos/cap5_offline.tex#L33) [confirmar con el autor] el 4 % se dedujo de los angulos de la tabla (TDD = 4.00 % en los 24 patrones de M = 0.87 y en el barrido en M); el paper dice 5 %.
- [capitulos/cap5_offline.tex:35](capitulos/cap5_offline.tex#L35) indicar el valor de Delta gamma_max (no se reporta en el paper).

## capitulos/cap6_tiemporeal.tex

- [capitulos/cap6_tiemporeal.tex:20](capitulos/cap6_tiemporeal.tex#L20) describir el modelo de estado del observador (oscilador por arm\'onico), sus matrices de covarianza y su sintonizaci\'on.
- [capitulos/cap6_tiemporeal.tex:113](capitulos/cap6_tiemporeal.tex#L113) precisar la normalizacion de g_c,n (a diferencia de q_n, este peso no lleva el factor V_dc/2).
- [capitulos/cap6_tiemporeal.tex:246](capitulos/cap6_tiemporeal.tex#L246) incluir el conteo de operaciones o el tiempo medido por etapa del Algoritmo 1.
- [capitulos/cap6_tiemporeal.tex:273](capitulos/cap6_tiemporeal.tex#L273) agregar una referencia de optimizacion para las condiciones KKT y para los metodos de penalizacion adaptativa.
- [capitulos/cap6_tiemporeal.tex:278](capitulos/cap6_tiemporeal.tex#L278) indicar el radio de la region de confianza (DG_MAX, fijado por el resto de Taylor con LIN_FRAC = 0.7).
- [capitulos/cap6_tiemporeal.tex:287](capitulos/cap6_tiemporeal.tex#L287) indicar los umbrales y contadores usados en cada criterio.
- [capitulos/cap6_tiemporeal.tex:288](capitulos/cap6_tiemporeal.tex#L288) cuantificar la frecuencia de reinicializaciones en operacion y la magnitud del transitorio.

## capitulos/cap7_resultados.tex

- [capitulos/cap7_resultados.tex:66](capitulos/cap7_resultados.tex#L66) si se dispone, agregar el espectro medido de PWM y H6-GDPWM en el prototipo para respaldar la igualdad de cumplimiento.
- [capitulos/cap7_resultados.tex:72](capitulos/cap7_resultados.tex#L72) agregar la validacion en PLECS (modelo de simulacion, que se valido y como se compara con el prototipo); el autor la agregara mas adelante.
- [capitulos/cap7_resultados.tex:118](capitulos/cap7_resultados.tex#L118) cuantificar P_sw,0 frente a la parte dependiente de la corriente.
- [capitulos/cap7_resultados.tex:134](capitulos/cap7_resultados.tex#L134) confirmar el significado de los circulos punteados en I_d < 0 de las Figs. 8-9 del paper.
- [capitulos/cap7_resultados.tex:200](capitulos/cap7_resultados.tex#L200) cuantificar la incertidumbre de la medicion diferencial de perdidas; con ahorros medidos de 0.5 W en baja carga, condiciona la afirmacion de menores perdidas en todos los puntos.
- [capitulos/cap7_resultados.tex:216](capitulos/cap7_resultados.tex#L216) si se dispone, agregar trazas de convergencia del optimizador (TDD, pesos kappa_n y perdidas modeladas por iteracion) y evidencia de reinicializaciones.
- [capitulos/cap7_resultados.tex:232](capitulos/cap7_resultados.tex#L232) si se dispone, respaldar con la corriente eficaz medida con y sin compensacion.
- [capitulos/cap7_resultados.tex:267](capitulos/cap7_resultados.tex#L267) la figura ubica el OPP de la tabla en 5 %. Los angulos de la tabla dan una TDD de 4.00 %; rehacer con ese valor si el autor lo confirma.
- [capitulos/cap7_resultados.tex:279](capitulos/cap7_resultados.tex#L279) si se dispone de resultados adicionales (por ejemplo, transitorios ante escalones de referencia de potencia o cambio de celda de phi con reinicializacion), agregarlos aqui; no estan en el paper. El autor tiene fotos y CSV de mediciones.
