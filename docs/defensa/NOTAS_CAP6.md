# Notas para la defensa: Capítulo 6

Material que se sacó de la tesis para simplificarla. No se compila con el documento. Sirve para preparar respuestas.

## ¿Por qué las pérdidas están al cuadrado?

- La conducción se reduce al **aumentar** los |t_i|. Un valor absoluto que se minimiza se puede reemplazar por desigualdades lineales, pero uno que se maximiza no. Tratarlo de forma exacta exigiría decidir la polaridad de cada pulso con variables enteras.
- t_i² es derivable en ancho nulo y crece con |t_i| sea cual sea el signo. Así no hay que fijar la polaridad.
- Los residuos cuadráticos tienen la misma forma que el término de distorsión, y el paso de Gauss-Newton solo requiere primeras derivadas.
- No es la única opción. Se podrían fijar los signos en cada iteración y usar las pérdidas sin elevar al cuadrado, que entonces solo aportarían al gradiente.
- En la conmutación el valor absoluto queda dentro de e_i. El cuadrado suaviza su quiebre en el cruce por cero de la corriente.
- Figura de apoyo: `fig_cuadrados.pdf`. Se genera con `PYTHONPATH=figures/fuentes python3 docs/defensa/fig_cuadrados.py`.

## ¿Qué signo aparece en la conmutación?

En la tesis, B_e se escribe con las derivadas de e_i. Al desarrollarlas,

    ∂e_i/∂γ_i     = E_on  · cos(γ_i − φ)     · sgn(sin(γ_i − φ))
    ∂e_i/∂γ_{i+d} = E_off · cos(γ_{i+d} − φ) · sgn(sin(γ_{i+d} − φ))

- El signo es el de la derivada del valor absoluto. No es una variable de decisión ni una variable entera.
- No vale siempre +1. Con φ = 0, los ascensos (γ_i entre 0 y π) dan +1 y los descensos (γ_{i+d} entre π y 2π) dan −1.
- En el código aparece como `sign(si)` y `sign(sd)`.

## ¿Por qué W es definida positiva si λ_u > 2λ_ℓc?

1. B_tᵀB_t es diagonal por bloques de 2×2. Cada bloque es [p_i; −p'_i][p_i, −p'_i], de rango uno, con valores propios 0 y p_i² + p'_i².
2. Como p_i y p'_i son senos al cuadrado, están entre 0 y 1. Entonces p_i² + p'_i² ≤ 2, y B_tᵀB_t ⪯ 2I.
3. JᵀQJ y λ_ℓB_eᵀB_e son semidefinidas positivas.
4. Por lo tanto W ⪰ (λ_u − 2λ_ℓc) I, definida positiva si λ_u > 2λ_ℓc.

Con λ_ℓ = 0.01, c = 4.4 W y λ_u = 1, el margen es 0.91. Con λ_u = 1, la condición equivale a λ_ℓ < 0.114.

## ¿Cómo se resuelve el paso con la fundamental como igualdad?

Las condiciones de optimalidad son

    W Δγ + J_1ᵀ ν = r
    J_1 Δγ        = h_1,   con h_1 = x*_1 − x_1

1. De la primera fila, Δγ = W⁻¹(r − J_1ᵀν).
2. Al sustituir en la segunda, S ν = J_1 W⁻¹ r − h_1, con S = J_1 W⁻¹ J_1ᵀ de 2×2.
3. W se factoriza una sola vez y se reutiliza para W⁻¹r y las dos columnas de W⁻¹J_1ᵀ.

- Las filas de J_1 son proporcionales a cos γ_i y sen γ_i. Solo son dependientes si todos los ángulos coinciden módulo π, lo que la separación mínima impide.
- La corrección de cada período usa hasta cuatro pasos de Newton de norma mínima sobre la fundamental exacta.

## ¿Se conserva el peso relativo entre conducción y conmutación?

No. El gradiente de un residuo cuadrático es proporcional al propio residuo.

- La conducción entra con un factor c·t_i en lugar de c/π.
- La conmutación entra con e_i, del orden de E_on, en lugar de 2f_1·I_cond.
- Como e_i está en joules por ampere, su cuadrado es muy pequeño. La conmutación queda ponderada entre seis y siete órdenes de magnitud por debajo de su participación real.

La etapa en línea reduce entonces principalmente la conducción. Es aceptable por dos motivos. La tabla ya minimiza las pérdidas totales en sus nodos y en torno a ellos cambian poco. Además, el papel del optimizador en línea es recuperar el cumplimiento de la norma, y el número de conmutaciones está fijado por d.

## Detalles de implementación

- **Región de confianza:** el paso se limita a 0.0075 rad si el patrón cumple la norma, valor con que el error de linealización no supera el 70 % del límite con margen de ningún armónico, y a 0.05 rad si no la cumple.
- **Intervalo en torno a la tabla:** ±0.6 rad por ángulo.
- **Barrera logarítmica:** peso μ_B = 1e-6. El paso consume a lo sumo una fracción τ_B = 0.9 de la holgura de cada restricción. Su Hessiano es semidefinido positivo, por lo que la condición sobre λ_u se mantiene.
- **Peso de la TDD:** el código tiene `W_TDD = 1`.
- **Costo:** B_tᵀB_t y B_eᵀB_e solo ocupan la diagonal y las diagonales ±d de W.

## Pesos adaptativos y multiplicadores de Lagrange

- Con una restricción activa, el peso se estabiliza en un valor que mantiene el armónico en su límite. Con una inactiva, baja a κ_min. Es análogo a un multiplicador de Lagrange, que es positivo si la restricción está activa y cero si no lo está.
- La analogía no es exacta, porque κ_min es 0.05 y no cero.
- El error de linealización puede retrasar la convergencia de los pesos, pero no cambia el punto en que se detienen, porque se actualizan con el espectro exacto. El cumplimiento depende de la exactitud del modelo del filtro y de la estimación de los armónicos de red.
