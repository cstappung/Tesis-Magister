# Lector párrafo a párrafo

App para leer o escuchar un capítulo párrafo a párrafo y dejar comentarios: uno general por
párrafo y otros sobre partes del texto seleccionadas. Mientras suena el audio, la frase que se
está leyendo queda marcada, y al tocar una frase el audio salta a ella. Como la app de revisión,
se publica como artifact **solo cuando el autor la pide**.

## Generar un capítulo

1. Compilar la tesis en el scratchpad: se necesita `main.aux` para los números de capítulos,
   secciones y figuras.
2. Instalar los motores de voz y descargar los modelos desde GitHub. Hugging Face y el servicio
   de voz de Microsoft están bloqueados en este entorno.
   - **Kokoro-82M** (recomendado: más natural), con las voces `ef_dora`, `em_alex` y `em_santa`:
     ```bash
     pip install kokoro-onnx
     curl -sLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
     curl -sLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
     ```
   - **Piper** (VITS), por ejemplo `es_AR-daniela-high`:
     ```bash
     pip install piper-tts
     curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-es_AR-daniela-high.tar.bz2 | tar xj
     ```
3. Generar los bloques, el audio (MP3 por párrafo, por voz) y las figuras en PNG. `--voz` se repite
   una vez por cada voz:
   ```bash
   python3 -I herramientas/lector_app/generar.py --tex capitulos/cap1_introduccion.tex --cap 1 \
     --titulo "Introducción" --aux BUILD/main.aux --bib Tesis.bib --figs . --out SALIDA \
     --voz kokoro:DIR_KOKORO:ef_dora --voz kokoro:DIR_KOKORO:em_alex \
     --voz piper:DIR_PIPER/es_AR-daniela-high.onnx
   ```
   El capítulo 1 tarda unos 4 minutos por voz con 4 CPU. `--sin-audio` sirve para revisar el
   texto rápido.
4. Copiar `index.html`, `lector.js` y `lector.css` a SALIDA, y también `../revision_app/vendor`
   como `vendor/`.
5. Publicar SALIDA como artifact desde archivos (todo lo que hay dentro, salvo LICENSE).

## Varios capítulos en un lector

Para dejar varios capítulos en el mismo artifact, cada uno se genera con `--prefijo C<n>` (los ids
quedan como `C3P01`) y luego se combinan:

```bash
python3 -I herramientas/lector_app/combinar.py --out SALIDA DIR_C1:colapsado DIR_C2:colapsado DIR_C3
```

`:colapsado` deja el capítulo plegado en el índice. Tocar el título de un capítulo lo pliega o
despliega. La exportación incluye los ids con su prefijo, así que se sabe a qué capítulo pertenece
cada comentario. Con tres capítulos y tres voces hay más de 256 archivos, así que se publican en
dos llamadas: la primera con `mode: replace` y la segunda con `mode: patch`.

## Ecuaciones, tablas y listas

- Las ecuaciones en bloque (`equation`, `align`) se muestran con KaTeX, con su número a la derecha, y no se leen en voz alta. Las macros sin argumentos de `main.tex` (`\Vdc`, `\fsw`, …) se pasan a KaTeX.
- Las tablas se compilan solas, con las macros y colores de `main.tex`, y se muestran como imagen bajo su título. Las citas dentro de la tabla se escriben como (Autor y cols., año).
- Los `\paragraph{...}` se muestran como título en negrita y las listas `description` se separan en un bloque por ítem.

## Pronunciación

`generar.py` convierte el LaTeX a texto hablado:
- lee las siglas con la tabla `SIGLAS` (IEEE como "i triple e", T-Type como "ti taip", SiC como "carburo de silicio");
- lee las unidades `\SI{}{}` en palabras;
- lee la matemática simple (`d=19` como "d igual a 19");
- omite las citas y lee `\citeA` como "Autor y colaboradores".

Si una palabra suena mal, se agrega a `SIGLAS` y se regenera.

## Respuestas

El botón **Generar comentarios para Claude**, seguido de **Copiar**, entrega un texto con cada
párrafo comentado. Cada párrafo trae su comienzo, el comentario general y los fragmentos
comentados, más un bloque JSON `=== DATOS PARA CLAUDE ===`. Los IDs (P01, P02, …) corresponden
al orden de los bloques del capítulo cuando se generó la app.

## Voces de mejor calidad en local

En un computador con acceso a Hugging Face (por ejemplo, con VoiceStudio) se pueden usar motores
más pesados (XTTS-v2, F5-TTS, Chatterbox u OmniVoice) o clonar una voz. Para eso hay que agregar a
`generar.py` una clase con un método `sintetizar(texto) -> (pcm_int16_bytes, sample_rate)` y un `id`,
igual que `VozKokoro`, y registrarla en `cargar_voz`. El resto (frases, tiempos y MP3) no cambia.

## Límite de archivos

Un artifact admite como máximo 512 archivos por versión, y cada llamada de publicación admite 256 rutas
entre `files` y `remove`. Con cuatro o más capítulos conviene publicar dos voces (Dora y Daniela),
quitando la tercera de `voces` en `datos.js`. Los capítulos que no cambian no se vuelven a subir:
basta un publish en modo patch con `datos.js`, las imágenes nuevas y el audio de los capítulos nuevos.

## Actualizar un capítulo sin rehacer todo el audio

`generar.py ... --reusar DIR_ANTERIOR` copia el audio de los párrafos cuyo texto hablado no cambió, aunque
cambie su número, y sintetiza solo los nuevos. `DIR_ANTERIOR` debe ser distinto de `--out`.

El autor usa solo la voz Dora (`kokoro:DIR_KOKORO:ef_dora`).
