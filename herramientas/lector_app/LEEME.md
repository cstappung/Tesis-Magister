# Lector párrafo a párrafo

App para leer o escuchar un capítulo párrafo a párrafo y dejar comentarios: uno general por
párrafo y otros sobre partes del texto seleccionadas. Mientras suena el audio, la frase que se
está leyendo queda marcada, y al tocar una frase el audio salta a ella. Como la app de revisión,
se publica como artifact **solo cuando el autor la pide**.

## Generar un capítulo

1. Compilar la tesis en el scratchpad: se necesita `main.aux` para los números de capítulos,
   secciones y figuras.
2. Instalar el motor de voz y descargar las voces Piper desde las versiones publicadas de
   sherpa-onnx en GitHub. Hugging Face y el servicio de voz de Microsoft están bloqueados en
   este entorno.
   ```bash
   pip install piper-tts
   for v in es_MX-claude-high es_AR-daniela-high; do
     curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-$v.tar.bz2 | tar xj -C VOCES
   done
   ```
3. Generar los bloques, el audio (MP3 por párrafo, por voz) y las figuras en PNG:
   ```bash
   python3 -I herramientas/lector_app/generar.py --tex capitulos/cap1_introduccion.tex --cap 1 \
     --titulo "Introducción" --aux BUILD/main.aux --bib Tesis.bib --figs . --voces VOCES --out SALIDA
   ```
   El capítulo 1 tarda unos 4 minutos con las dos voces. `--sin-audio` sirve para revisar el
   texto rápido.
4. Copiar `index.html`, `lector.js` y `lector.css` a SALIDA, y también `../revision_app/vendor`
   como `vendor/`.
5. Publicar SALIDA como artifact desde archivos (todo lo que hay dentro, salvo LICENSE).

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
