# Pendientes (TODO) de la tesis

Generado automaticamente desde los comentarios `% TODO` del codigo LaTeX.
Total: 30 pendientes.


## main.tex

- [main.tex:140](main.tex#L140) nombre completo del autor
- [main.tex:147](main.tex#L147) correo institucional
- [main.tex:152](main.tex#L152) completar comision, invitado y representante de Postgrado

## capitulos/apendiceA.tex

- [capitulos/apendiceA.tex:51](capitulos/apendiceA.tex#L51) si se desea, agregar aqui la forma exacta de la correccion de Newton de la fundamental aplicada en cada muestra y la factorizacion empleada (Cholesky u otra) en la implementacion en el OP4510.

## capitulos/cap1_introduccion.tex

- [capitulos/cap1_introduccion.tex:5](capitulos/cap1_introduccion.tex#L5) agregar referencias de contexto sobre la penetracion de convertidores conectados a la red (no estan en el paper base).
- [capitulos/cap1_introduccion.tex:102](capitulos/cap1_introduccion.tex#L102) indicar el estado de envio del articulo de revista y los coautores.

## capitulos/cap2_fundamentos.tex

- [capitulos/cap2_fundamentos.tex:11](capitulos/cap2_fundamentos.tex#L11) agregar referencia general sobre la topologia T-Type (no esta en el paper base).
- [capitulos/cap2_fundamentos.tex:46](capitulos/cap2_fundamentos.tex#L46) agregar referencia general de dise\~no de filtros LCL (no esta en el paper base).
- [capitulos/cap2_fundamentos.tex:66](capitulos/cap2_fundamentos.tex#L66) verificar los valores de la Tabla y la regla de 25 % para pares con el texto de IEEE Std 519-2022 (Tabla 2, V <= 69 kV); los valores impares coinciden con la escalera de la Fig. 6(b) del paper.
- [capitulos/cap2_fundamentos.tex:100](capitulos/cap2_fundamentos.tex#L100) referencia general sobre PD-PWM y elecci\'on de m_f (no esta en el paper base).
- [capitulos/cap2_fundamentos.tex:155](capitulos/cap2_fundamentos.tex#L155) ampliar la revision con trabajos adicionales (por ejemplo, de los ultimos dos a\~nos) si el comite lo solicita; el paper base cita 30 referencias.

## capitulos/cap4_perdidas.tex

- [capitulos/cap4_perdidas.tex:151](capitulos/cap4_perdidas.tex#L151) [verificar] los valores de E y P_sw,0 de la tabla son los del codigo en tiempo real (RTOPP_D19_simple_rip.m). P_sw,0 = 3.84 W por rama no es compatible con las perdidas de conmutacion de ~3 W trifasicas de la Fig. 7.1(e); confirmar contra el modelo usado en Julia para la LUT y las figuras. Opcional: figura del ajuste.

## capitulos/cap5_offline.tex

- [capitulos/cap5_offline.tex:35](capitulos/cap5_offline.tex#L35) indicar el valor de Delta gamma_max (no se reporta en el paper).
- [capitulos/cap5_offline.tex:55](capitulos/cap5_offline.tex#L55) agregar referencias bibliograficas de Julia, JuMP e Ipopt.
- [capitulos/cap5_offline.tex:98](capitulos/cap5_offline.tex#L98) agregar el espectro o la TDD simulada del OPP de la tabla antes de la optimizacion en linea, que respalde que queda en el limite de 5%.

## capitulos/cap6_tiemporeal.tex

- [capitulos/cap6_tiemporeal.tex:20](capitulos/cap6_tiemporeal.tex#L20) describir el modelo de estado del observador (oscilador por arm\'onico), sus matrices de covarianza y su sintonizaci\'on.
- [capitulos/cap6_tiemporeal.tex:113](capitulos/cap6_tiemporeal.tex#L113) precisar la normalizacion de g_c,n (a diferencia de q_n, este peso no lleva el factor V_dc/2).
- [capitulos/cap6_tiemporeal.tex:240](capitulos/cap6_tiemporeal.tex#L240) incluir el conteo de operaciones o el tiempo medido por etapa del Algoritmo 1.
- [capitulos/cap6_tiemporeal.tex:267](capitulos/cap6_tiemporeal.tex#L267) agregar una referencia de optimizacion para las condiciones KKT y para los metodos de penalizacion adaptativa.
- [capitulos/cap6_tiemporeal.tex:272](capitulos/cap6_tiemporeal.tex#L272) indicar el radio de la region de confianza (DG_MAX, fijado por el resto de Taylor con LIN_FRAC = 0.7).
- [capitulos/cap6_tiemporeal.tex:281](capitulos/cap6_tiemporeal.tex#L281) indicar los umbrales y contadores usados en cada criterio.
- [capitulos/cap6_tiemporeal.tex:282](capitulos/cap6_tiemporeal.tex#L282) cuantificar la frecuencia de reinicializaciones en operacion y la magnitud del transitorio.

## capitulos/cap7_resultados.tex

- [capitulos/cap7_resultados.tex:66](capitulos/cap7_resultados.tex#L66) si se dispone, agregar el espectro medido de PWM y SV-GDPWM en el prototipo para respaldar la igualdad de cumplimiento.
- [capitulos/cap7_resultados.tex:72](capitulos/cap7_resultados.tex#L72) agregar la validacion en PLECS (modelo de simulacion, que se valido y como se compara con el prototipo); el autor la agregara mas adelante.
- [capitulos/cap7_resultados.tex:118](capitulos/cap7_resultados.tex#L118) cuantificar P_sw,0 frente a la parte dependiente de la corriente.
- [capitulos/cap7_resultados.tex:134](capitulos/cap7_resultados.tex#L134) confirmar el significado de los circulos punteados en I_d < 0 de las Figs. 8-9 del paper.
- [capitulos/cap7_resultados.tex:200](capitulos/cap7_resultados.tex#L200) cuantificar la incertidumbre de la medicion diferencial de perdidas; con ahorros medidos de 0.5 W en baja carga, condiciona la afirmacion de menores perdidas en todos los puntos.
- [capitulos/cap7_resultados.tex:216](capitulos/cap7_resultados.tex#L216) si se dispone, agregar trazas de convergencia del optimizador (TDD, pesos kappa_n y perdidas modeladas por iteracion) y evidencia de reinicializaciones.
- [capitulos/cap7_resultados.tex:232](capitulos/cap7_resultados.tex#L232) si se dispone, respaldar con la corriente eficaz medida con y sin compensacion.
- [capitulos/cap7_resultados.tex:278](capitulos/cap7_resultados.tex#L278) si se dispone de resultados adicionales (por ejemplo, transitorios ante escalones de referencia de potencia o cambio de celda de phi con reinicializacion), agregarlos aqui; no estan en el paper. El autor tiene fotos y CSV de mediciones.
