# Notas para la defensa: Capítulo 7

Material que se sacó de la tesis para simplificarla, y preguntas probables. No se compila con el documento.

## Si la TDD baja de 4 % a cerca de 1.5 % casi sin costo, ¿para qué sirve el margen de TDD?

- Lo que ocupa el RT-OPP no es la TDD, sino los **límites individuales**. Entre los órdenes 23 y 49 sus armónicos llegan al 90 % del límite, y los de PWM quedan muy por debajo.
- Una portadora concentra su contenido en bandas laterales. Para cumplir debe llevarlas sobre el orden 50, y eso fija su frecuencia.
- El patrón optimizado reparte el contenido entre los armónicos según lo que permite cada límite. Por eso cumple con 1900 Hz equivalentes en lugar de 2850 Hz.
- Se sacó la figura "El margen armónico como recurso" porque mostraba al OPP de 4 % y al RT-OPP de 1.5 % con las mismas pérdidas, y llevaba directo a esta pregunta.

## ¿Cómo se mantiene el balance del punto medio?

- Con simetría de media onda, u(θ+π) = −u(θ) e i(θ+π) = −i(θ). La corriente hacia el punto medio, (1−|u|)·i, tiene entonces solo armónicos impares. Al sumar las tres fases quedan los múltiplos impares de tres.
- Por eso su valor medio es cero y la tensión no se desplaza, pero oscila a 150 Hz.
- Ser trifásico cancela la componente de 50 Hz, pero los múltiplos impares de tres de las tres fases se suman. Con las corrientes medidas y 600 µF, una sola fase del RT-OPP daría unos 37 V y las tres juntas unos 36 V. El rizado es similar con el triple de potencia, es decir, cerca de un tercio para igual potencia. No conviene decir que es menor que con una sola fase sin esta aclaración.
- Medición a 20 A, oscilación total: RT-OPP 33 V, H6-GDPWM 29 V, PWM 15 V. Amplitud del tercer armónico: 14.2, 13.6 y 7.5 V.
- Comprobación: con la corriente medida, la oscilación corresponde a unos 690 µF por condensador, frente a los 600 µF reales.
- En PWM, la tensión del punto medio se obtuvo de la tensión del convertidor, que vale 750 − v_PM en P y −v_PM en N. El mismo método aplicado al OPP y a H6-GDPWM da el tercer armónico con menos de 3 % de diferencia respecto de la medición directa.

## ¿Por qué las pérdidas son mayores con I_q positivo?

- El condensador de 46 µF consume ω·C·V = 314 · 46 µF · 327 V ≈ 4.7 A de corriente reactiva.
- El convertidor conduce la suma de esa corriente y la de red. En (10, 10) conduce unos 17.8 A, y en (10, −10) unos 11.3 A.
- Ordenados por esa corriente, los ocho puntos dan pérdidas del modelo siempre crecientes en el RT-OPP: de 2.4 W con 5.3 A a 12.7 W con 20.5 A.

## ¿Se pueden medir ahorros de 0.5 W con potencias de varios kilowatts?

Es la pregunta más delicada del capítulo y **falta una respuesta con datos**.

- La pérdida es la resta de dos potencias grandes. En el punto nominal, 15.6 W sobre 9.8 kW son un 0.16 %. Un error de lectura de 0.02 % en una sola de las potencias ya equivale a unos 2 W.
- A favor: las modulaciones se comparan con el mismo equipo y en el mismo punto, por lo que un error sistemático afecta a todas por igual y se cancela en gran parte en la diferencia.
- El fabricante indica para el PW6001 una exactitud básica de ±0.02 % en potencia, y de ±0.07 % al sumar la sonda de corriente.
- Por preparar: la exactitud en los rangos usados, la cantidad de repeticiones y su dispersión, y el orden en que se midieron las modulaciones.
- Los ahorros más pequeños respecto de PWM son 0.4 W en (7.1, −7.1), 0.5 W en (0, −10) y 0.8 W en (10, −10).

## ¿El rizado explica realmente la diferencia con el modelo?

- Estimación simple para la conducción en el punto nominal: 3·R·I_rizado², con R = 11 mΩ si conduce un dispositivo y 22 mΩ si conducen dos.
  - RT-OPP, 5.66 A: entre 1.1 y 2.1 W.
  - PWM, 3.00 A: entre 0.3 y 0.6 W.
- La diferencia entre ambos es de 0.8 a 1.5 W, frente a los 1.9 W que separan en promedio sus desviaciones. El resto correspondería a la mayor corriente en los instantes de conmutación.
- La razón entre ambos rizados está entre 1.6 y 2.3 en todo el rango.

## En el segundo ensayo, ¿el quinto armónico queda dentro de norma?

- La tesis indica solo que la corriente de quinto armónico baja a cerca de un tercio y que las pérdidas bajan 6.3 %. No afirma que ese ensayo cumpla la norma.
- El cumplimiento se muestra con el ensayo principal (Fig. 7.8), donde el quinto queda en 2.0 % y el séptimo en 2.7 %, con un límite de 4 %.

## ¿Cuánto aporta el término que no depende de la corriente?

- P_sw,0 suma 0.9 W en las tres fases. Es parte de los cerca de 3 W de conmutación del RT-OPP, y explica en parte que casi no cambien con la corriente.

## ¿De dónde salen las figuras?

- Los mapas de la Fig. 7.4 se redibujaron con los polígonos del SVG del paper, sin recalcular nada.
- Las Figs. 7.5 y 7.6 usan los paneles originales del paper, solo con los rótulos en castellano.
- La TDD y los espectros se midieron en píxeles sobre las imágenes del paper. Las TDD que resultan de esos espectros coinciden con las publicadas: 1.54, 1.21 y 0.88 % en simulación, y 29.5 y 3.9 % en el ensayo.
- Los puntos con I_d < 0 son un reflejo de los medidos, no mediciones.

## Validación en PLECS

- No va en la tesis. Se muestra en los anexos de la presentación.
