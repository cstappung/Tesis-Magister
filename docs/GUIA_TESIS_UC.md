# Guía interna: qué va en cada sección de la tesis y cómo

Documento de trabajo para redactar y revisar la tesis. Resume las normas de la UC
aplicables y las traduce a reglas concretas para este repositorio.

**Fuentes** (revisadas en diciembre de 2026):

1. *Normalización de las Tesis de grado o titulación*, Bibliotecas UC, 2025 (22 p.).
   Es la guía de https://guiastematicas.bibliotecas.uc.cl/normalizaciontesis/inicio.
   Las láminas web (Genially) de esa página las transcribió el autor en
   `docs/fuentes/guia_web_UC.txt`. Coinciden con el PDF y agregan los detalles
   marcados con *(láminas)* en este documento. Bibliotecas UC las presenta como
   sugerencias: si la Escuela tiene su propio reglamento, ese manda.
2. Normas DIIPEI (Dirección de Investigación, Innovación y Postgrado de la Escuela de
   Ingeniería) para tesis de magíster.
3. Recomendaciones para la entrega de tesis digitales (SIBUC).
4. Formulario de aprobación del borrador y de la defensa.
5. Cartas de autorización (poder simple) del estudiante y del profesor supervisor para
   publicar la tesis en el repositorio de la biblioteca.

**Prioridad entre fuentes.** Las normas DIIPEI y la plantilla oficial de la Escuela
(`pucthesis4.cls`) mandan sobre la guía general de Bibliotecas. La guía de Bibliotecas
sirve para todo lo que las normas DIIPEI no fijan.

---

## 1. Orden de las partes

| # | Parte | Obligatoria | Numeración |
|---|-------|-------------|------------|
| 1 | Portada | Sí | Sin número visible |
| 2 | Derecho de autor (©) | Sí | Romana |
| 3 | Hoja de calificaciones / comisión | Según la Escuela | Romana |
| 4 | Dedicatoria | No | Romana |
| 5 | Agradecimientos | No | Romana |
| 6 | Tabla de contenido | Sí | Romana |
| 7 | Índice de tablas | Sí, si hay tablas | Romana |
| 8 | Índice de figuras | Sí, si hay figuras | Romana |
| 9 | Abreviaturas / nomenclatura | Recomendada | Romana |
| 10 | Resumen | Sí | Romana |
| 11 | Abstract | Sí (DIIPEI) | Romana |
| 12 | Introducción | Sí | Árabe, desde 1 |
| 13 | Cuerpo (capítulos) | Sí | Árabe |
| 14 | Conclusiones | Sí | Árabe |
| 15 | Glosario | No | Árabe |
| 16 | Bibliografía | Sí | Árabe |
| 17 | Anexos / apéndices | No | Árabe, continuando el texto |

## 2. Páginas preliminares

### Portada
- Orden de arriba hacia abajo:
  1. Marca UC.
  2. Unidad académica en mayúsculas (ESCUELA DE INGENIERÍA).
  3. Título en mayúsculas.
  4. "POR" y el nombre completo del autor en mayúsculas.
  5. Frase: "Tesis presentada a la Escuela de Ingeniería de la Pontificia Universidad
     Católica de Chile para optar al grado académico de Magíster en Ciencias de la
     Ingeniería".
  6. Profesor supervisor y, si corresponde, la comisión.
  7. Mes (con mayúscula inicial) y año.
  8. Ciudad y país: Santiago, Chile.
- La plantilla `pucthesis4.cls` genera su propia portada ("Tesis para optar al grado
  de...", "Profesor Supervisor", "Santiago de Chile, mes año"). Como es la plantilla
  oficial de la Escuela, se mantiene. Solo se ajusta si DIIPEI pide el formato de
  Bibliotecas.
- Detalles *(láminas)*:
  - La marca UC va arriba a la izquierda y la unidad académica bajo ella, alineada a
    la derecha.
  - El título va centrado y a doble espacio si ocupa varias líneas, sin cortar
    palabras, sin comillas y sin subrayar.
  - Puede llevar un subtítulo bajo el título, sin mayúsculas sostenidas.
  - El grado va en minúsculas salvo las iniciales.
  - La línea © va en la portada bajo el lugar, en su reverso o en ambos.
- El título no lleva abreviaturas sin desarrollar. Debe ser el mismo en la portada, en
  los metadatos del PDF y en los formularios.

### Derecho de autor
- Línea "© año, nombre completo" y una de las dos declaraciones de reproducción de la
  guía:
  - reproducción total o parcial con fines académicos citando la fuente;
  - o la versión restrictiva.
- En la plantilla lo produce `\copyrightline`. Hay que verificar que el nombre completo
  quede bien escrito.

### Calificaciones (opcional)
- Va después de la portada y repite sus datos.
- La firma o la nota va a la derecha del nombre del profesor guía y de cada miembro
  de la comisión.

### Dedicatoria
- Breve, alineada abajo a la derecha. Es opcional.

### Agradecimientos
- Encabezado AGRADECIMIENTOS. Tono sobrio, a lo sumo una página.
- Se menciona el financiamiento si existe. En esta tesis no hay.

### Tabla de contenido e índices
- Se generan automáticamente y deben coincidir con los títulos reales.
- Las tablas y las figuras se numeran por capítulo (Tabla 5.2, Figura 3.2). La
  plantilla ya lo hace.
- *(láminas)* La guía dice que el número de capítulo y el correlativo se separan con
  guion, pero su propio ejemplo usa punto. Se mantiene el punto, que es lo que hace la
  plantilla, y se usa de forma uniforme.
- La tabla de contenidos se revisa al final, cuando las páginas ya son definitivas. Sus
  sangrías deben mostrar la jerarquía.
- Los títulos cortos (argumento opcional de `\caption[...]`) deben ser frases breves y
  descriptivas.

### Resumen y Abstract
- Contenido: objetivo, método, resultados y conclusiones principales.
- No lleva citas, figuras ni ecuaciones.
- Extensión: entre 100 y 300 palabras y a lo sumo una página (DIIPEI). El Abstract va en
  la página siguiente y es una traducción fiel del Resumen.
- Se recomiendan palabras clave al final de ambos.
- **Estado actual:** `resumen.tex` tiene unas 365 palabras con código LaTeX y
  `abstract.tex` unas 304. Hay que contar las palabras del texto compilado y recortar
  hasta 300.

## 3. Introducción (Capítulo 1)

Debe contener, según la guía de Bibliotecas:

| Elemento | Obligatorio | Dónde está hoy en el Cap. 1 |
|----------|-------------|-----------------------------|
| a) Antecedentes breves (investigación previa) | Sí | 1.1 Motivación y 1.2 Estado del arte |
| b) Relevancia: actualidad, aporte científico o tecnológico, qué tan extendido está el problema y usos posibles de los resultados *(láminas)* | Sí | Párrafo inicial y 1.1 Motivación |
| c) Formulación clara del problema, objetivos generales y naturaleza del estudio | Sí | Recuadro del problema, 1.3 Hipótesis y 1.4 Objetivos |
| d) Resumen de cómo se lograron los objetivos (metodología) | Sí | Sección de metodología |
| e) Motivación personal o del estudio | Opcional | 1.1 |
| f) Orientación al lector (estructura del documento) | Sí | 1.8 Estructura |

Reglas:
- **"La introducción no debe incluir resultados o conclusiones."**
  - El recuadro "Resultados principales" (36%/34%, 42%/11%, TDD 29.5→3.9%) de la
    sección de contribuciones incumple esta regla. Opciones: eliminarlo, o moverlo a
    las conclusiones o al resumen.
  - Las contribuciones se enuncian como aportes, no como resultados numéricos.
- Las contribuciones siguen el texto del artículo, traducido. No se usa la palabra
  "refinamiento"; en su lugar se dice "optimización en tiempo real".
- Las publicaciones derivadas pueden listarse en la introducción.
- La naturaleza o el tipo de estudio se dice de forma explícita.
- Cada objetivo específico remite al capítulo donde se cumple.
- La hipótesis va con un criterio verificable de cumplimiento.

## 4. Cuerpo (Capítulos 2 a 7)
- Detalle del problema, marco teórico, metodología y resultados, en ese orden lógico.
- Cada capítulo abre con un párrafo que dice qué hace y cómo se conecta con el
  anterior, y cierra con una síntesis breve.
- Las citas van en todo el cuerpo, en formato APA (apacite).
- *(láminas)* Las notas al pie se usan con moderación. Sirven para:
  - dar una fuente sin entorpecer la lectura;
  - sugerir bibliografía adicional;
  - remitir a otra obra ("cfr.");
  - ampliar o matizar una afirmación;
  - traducir una cita.
- Los resultados se presentan con figuras y tablas citadas en el texto antes de
  aparecer.

## 5. Conclusiones (Capítulo 8)
- No son un resumen de la tesis.
- Deben contener:
  - los resultados centrales interpretados;
  - la confirmación o refutación explícita de la hipótesis, con su criterio;
  - el cumplimiento de cada objetivo específico (tabla de trazabilidad);
  - los aportes a la disciplina (las contribuciones);
  - unas conclusiones generales;
  - las limitaciones;
  - las recomendaciones y el trabajo futuro.
- Aquí sí van los números principales (pérdidas y TDD).

## 6. Páginas finales
- **Glosario** (opcional): en esta tesis lo cubre la lista de abreviaturas.
- **Bibliografía:**
  - Estilo APA.
  - Se usa "et al." desde la primera cita cuando hay tres o más autores (DIIPEI).
  - Debe estar completa: toda cita está en la lista y toda entrada está citada.
- **Anexos:**
  - Contienen información complementaria que no es imprescindible para entender la
    tesis.
  - Se paginan a continuación del texto y cada uno se cita en el cuerpo.
- **Material acompañante** *(láminas)*: códigos, videos o datos en un soporte aparte,
  rotulado con el título y el autor. Aquí podría ir el código de Julia y MATLAB, si se
  decide entregarlo.

## 7. Presentación y formato

| Aspecto | Norma | Estado en la plantilla |
|---------|-------|------------------------|
| Letra | Times New Roman 12 | `times` y 12pt ✔ |
| Interlineado | 1,5 | `\baselinestretch 1.5` ✔ |
| Márgenes | Superior e izquierdo 4 cm; derecho e inferior 2,5 cm | Izquierdo ≈ 4 cm ✔; verificar el superior y el inferior en el PDF |
| Cursiva | Solo para palabras en otro idioma | Criterio adoptado: *solver* va siempre en cursiva (`\textit{solver}`). Los nombres propios (T-Type, Ipopt, MATLAB) y las siglas no llevan cursiva |
| Numeración | Romana en preliminares, árabe desde la Introducción | ✔ plantilla |
| Títulos de figuras y tablas | **Título arriba y fuente abajo** (recomendaciones SIBUC y guía) | Las figuras tienen hoy el caption abajo. Hay que decidir con la Escuela; la plantilla `pucthesis` suele aceptar el caption de figura abajo |
| Fuente de figuras | "Fuente: elaboración propia" o "adaptado de [cita]" bajo cada figura ajena | Decisión del autor (ronda 1): todas las figuras finales son de elaboración propia, así que el título se mantiene abajo y no se agrega fuente. Si queda alguna figura ajena, se reemplaza |
| Idioma | Castellano. Figuras con rótulos en inglés: explicar los términos | Ya está explicado al inicio del Cap. 7 |
| Jerarquía de títulos | Clara y consistente | ✔ |

## 8. Entrega digital (SIBUC)
- Un solo archivo PDF con toda la tesis, incluidos los anexos.
- Imágenes de 300 dpi como máximo, en formato JPG, GIF o PNG cuando se rasterizan.
- Nombre del archivo: `apellido_nombre.pdf`, por ejemplo `stappung_carlos.pdf`.
- Se entrega con las cartas de autorización firmadas (estudiante y supervisor) para
  publicarla en el repositorio.

## 9. Trámite de defensa (DIIPEI)
1. Entregar el borrador a la comisión: supervisor, integrante, invitado y
   representante de postgrado. Cada uno firma la recepción y tiene **3 semanas** para
   revisarlo.
2. Presentar el formulario de aprobación del borrador **5 días hábiles** antes de la
   defensa.
3. Para optar a **Distinción Máxima** se requiere un artículo enviado a una revista WoS.
   Aplica el artículo para IEEE TPEL.
4. Una tesis en formato de artículo exigiría al menos un artículo enviado a una revista
   ISI más un capítulo introductorio. Esta tesis usa el formato tradicional, así que no
   aplica.

## 10. Lista de verificación antes de entregar
- [ ] Portada con el nombre completo, el título exacto, el supervisor y la comisión, y
      "Enero 2027".
- [ ] © con el nombre completo.
- [ ] Resumen y Abstract de 300 palabras o menos, en una página cada uno, sin citas.
- [ ] La introducción no tiene resultados numéricos.
- [ ] La hipótesis se confirma o refuta explícitamente en el Cap. 8.
- [ ] Cada figura ajena indica su fuente.
- [ ] No quedan `\todo{}` ni `% TODO` (ver `PENDIENTES.md`).
- [ ] La bibliografía está completa y en APA, con "et al." desde la primera cita.
- [ ] Un solo PDF llamado `apellido_nombre.pdf`.
- [ ] Formularios de la comisión y cartas de autorización firmados.
