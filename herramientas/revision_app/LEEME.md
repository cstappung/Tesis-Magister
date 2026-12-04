# App de revisión

Plantilla de la app de revisión detallada. Claude la adapta y la publica como
artifact de claude.ai **solo cuando el autor pide explícitamente usarla**.
Viene de la app usada en la ronda 2 de revisión del paper.

## Flujo

1. El autor pide una revisión con la app.
2. Claude copia esta carpeta a su scratchpad. Escribe `datos.js` con los ítems de la ronda
   y agrega a `img/` los recortes del PDF, si los hay.
3. Claude publica la carpeta como artifact desde archivos (`index.html`, `app.js`, `app.css`,
   `datos.js`, `vendor/katex/...`, `img/...`) y entrega el enlace.
4. El autor revisa desde el computador o el celular y pulsa **Generar respuestas para Claude**.
   Después pulsa **Copiar** y pega el texto en el chat. Si abrió la app localmente, también
   puede descargar el `.txt`.
5. Claude lee el bloque `=== DATOS PARA CLAUDE ===` y aplica los cambios.

## Formato de `datos.js`

```js
window.RONDA = {
  ronda: 1, documento: "tesis",          // "tesis" o "paper"
  fecha: "AAAA-MM-DD", titulo: "Tema de la ronda",
  items: [{
    id: "C4a",                            // único; se usa en la respuesta
    pag: 40, seccion: "Cap. 4. ...",
    tipo: "cambio",                       // cambio | eliminar | mover | pregunta | info
    imgs: ["img/C4a.jpg"],                // recortes del PDF (opcional)
    marca: "comentario del autor",        // lo que anotó
    entendi: "cómo lo entendió Claude",
    original: "texto LaTeX actual",       // admite $...$, \'a, \SI{..}{..}, \cite, \ref
    propuesta: "texto LaTeX propuesto",
    opciones: [{ titulo: "B: ...", texto: "..." }],   // alternativas (opcional)
    ver_antes: "LaTeX de ecuación", ver_despues: "...", // vista renderizada (opcional)
    extras: [{ donde: "...", original: "...", propuesta: "..." }], // cambios ligados (opcional)
    nota: "explicación de Claude"
  }]
};
```

Botones según el tipo de ítem:

- **cambio, eliminar y mover:** Aplicar, Aplicar con cambios, Proponer otra cosa, No cambiar, Explícame más y Dejar pendiente.
- **info:** Entendido, No estoy de acuerdo, Explícame más y Dejar pendiente.
- **pregunta:** Responder y Dejar pendiente.

## Adaptaciones respecto de la app del paper

- La exportación muestra el texto con un botón **Copiar**, porque el artifact bloquea las descargas.
- `confirm()` se eliminó porque el artifact lo bloquea. localStorage se usa con try/catch.
- Los acentos LaTeX (`\'a`, `\~n`, `\'{\i}`), `\SI{}{}` y `\ang{}` se muestran como texto.
- Los títulos son genéricos (`documento`) y la clave de guardado depende del documento y la ronda.
