# Instrucciones para Claude

- El autor escribe en castellano: responder siempre en castellano.
- Después de cada cambio: commit, push, abrir PR a `main` y hacer merge sin preguntar.
- Compilar en una copia de las fuentes en el scratchpad, no en el repositorio.
- `PENDIENTES.md` se regenera desde los comentarios `% TODO`, y `CAMBIOS.md` registra cada actualización.

## Revisiones con la app

Solo cuando el autor lo pida explícitamente ("usa la app", "hagamos una revisión con la app"),
preparar la revisión con `herramientas/revision_app/` y publicarla como artifact. El
procedimiento está en su `LEEME.md`. Si no lo pide, seguir trabajando como siempre
(cambios directos y preguntas en el chat).

## Lector de capítulos

Cuando el autor pida leer o escuchar un capítulo párrafo a párrafo, usar
`herramientas/lector_app/`. Genera el texto y el audio con voces Piper y se publica como
artifact; el procedimiento está en su `LEEME.md`.

## Normas UC

Antes de redactar o revisar una sección, consultar `docs/GUIA_TESIS_UC.md` (qué va en cada
parte, formato, entrega y trámite de defensa).
