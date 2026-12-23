/* Lector parrafo a parrafo de un capitulo de la tesis: texto, audio con la frase
   que suena marcada, comentarios generales y comentarios sobre texto seleccionado.
   Junta todo en un texto para Claude (Copiar; Descargar si se abre localmente). */
(function () {
  'use strict';
  var L = window.LECTOR, B = L.bloques;
  // Varios capitulos (salida de combinar.py) o uno solo (salida de generar.py).
  var CAPS = L.capitulos || [{ num: L.capitulo, titulo: L.titulo, colapsado: false }];
  var MULTI = CAPS.length > 1;
  function capDe(b) { return b.cap || CAPS[0].num; }
  function infoCap(n) { for (var i = 0; i < CAPS.length; i++) if (CAPS[i].num === n) return CAPS[i]; return CAPS[0]; }
  function idCorto(b) { return b.id.replace(/^C\d+/, '').slice(1); }
  var CLAVE = 'lector_tesis_cap' + CAPS.map(function (c) { return c.num; }).join('-') + (L.version ? '_' + L.version : '');
  var MARCA = '=== DATOS PARA CLAUDE (no editar debajo de esta linea) ===';
  var st = { com: {}, actual: -1, col: null, voz: (L.voces[0] || {}).id || '', vel: '1', seguir: true };
  var hayStorage = true;
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function cargar() {
    try { var g = localStorage.getItem(CLAVE); if (g) { var o = JSON.parse(g); for (var k in o) st[k] = o[k]; } }
    catch (e) { hayStorage = false; }
  }
  function guardar() { try { localStorage.setItem(CLAVE, JSON.stringify(st)); } catch (e) { hayStorage = false; } }
  function c(id) { return st.com[id] || (st.com[id] = { ok: false, general: '', marcas: [] }); }
  function tieneCom(id) { var x = st.com[id]; return !!(x && (x.general.trim() || x.marcas.length)); }
  function revisado(id) { var x = st.com[id]; return !!(x && (x.ok || tieneCom(id))); }
  function textoPlano(b) {
    var d = document.createElement('div');
    d.innerHTML = b.partes.map(function (p) { return p.html; }).join(' ');
    d.querySelectorAll('.m').forEach(function (m) {
      try {
        var t = document.createElement('span'); katex.render(m.textContent, t, { throwOnError: false, macros: L.macros || {} });
        var vis = t.querySelector('.katex-html'); m.textContent = vis ? vis.textContent : m.textContent;
      } catch (e) { }
    });
    d.querySelectorAll('.md').forEach(function (m) { m.textContent = ' [ecuación ' + (m.querySelector('.mdn') || {}).textContent + '] '; });
    return d.textContent.replace(/\s+/g, ' ').trim();
  }
  var RES = B.map(textoPlano);
  function voz() { for (var i = 0; i < L.voces.length; i++) if (L.voces[i].id === st.voz) return L.voces[i]; return L.voces[0]; }
  var NOMBRE_VOZ = { 'kokoro-ef_dora': 'Dora (Kokoro, natural)', 'kokoro-em_alex': 'Alex (Kokoro, natural)',
    'kokoro-em_santa': 'Santa (Kokoro)', 'es_MX-claude-high': 'Claude (Piper, México)', 'es_AR-daniela-high': 'Daniela (Piper, Argentina)' };

  // ---------------------------------------------------------------- lista
  function pintarLista() {
    var f = $('fEstado').value, q = $('fBuscar').value.trim().toLowerCase(), h = [], grupo = null, capAct = null;
    B.forEach(function (b, i) {
      var cn = capDe(b);
      if (MULTI && cn !== capAct) {
        capAct = cn; grupo = null;
        var bc = B.filter(function (y) { return capDe(y) === cn; });
        var rc = bc.filter(function (y) { return revisado(y.id); }).length;
        h.push('<li class="cap' + (st.col[cn] ? ' plegado' : '') + '" data-c="' + cn + '"><span class="fl">' + (st.col[cn] ? '▸' : '▾') +
          '</span>Capítulo ' + cn + '. ' + esc(infoCap(cn).titulo) + '<span class="cn">' + rc + '/' + bc.length + '</span></li>');
      }
      if (MULTI && st.col[cn]) return;
      if (f === 'sin' && revisado(b.id)) return;
      if (f === 'com' && !tieneCom(b.id)) return;
      if (q && RES[i].toLowerCase().indexOf(q) < 0) return;
      var g = b.subsec || b.sec || 'Inicio del capítulo';
      if (g !== grupo) { h.push('<li class="grupo">' + esc(g) + '</li>'); grupo = g; }
      var pt = tieneCom(b.id) ? 'com' : (revisado(b.id) ? 'ok' : '');
      h.push('<li class="it' + (i === st.actual ? ' activo' : '') + '" data-i="' + i + '"><span class="pt ' + pt + '"></span>' +
        '<span class="id">' + idCorto(b) + '</span><span class="res">' + esc(RES[i].slice(0, 110)) + '</span></li>');
    });
    $('items').innerHTML = h.join('') || '<li class="grupo">Nada que mostrar</li>';
    var vis = B.filter(function (b) { return !st.col[capDe(b)]; });
    var n = vis.filter(function (b) { return revisado(b.id); }).length;
    $('pfill').style.width = (vis.length ? 100 * n / vis.length : 0) + '%';
    $('ptexto').textContent = n + ' de ' + vis.length + ' párrafos revisados';
    var a = $('items').querySelector('.activo'); if (a && a.scrollIntoViewIfNeeded) a.scrollIntoViewIfNeeded(false);
  }

  // ---------------------------------------------------------------- parrafo
  function htmlPartes(b) {
    var h = [], enLista = false, k;
    function s(p, k) { return '<span class="s" data-k="' + k + '">' + p.html + '</span>'; }
    var cuerpo = [];
    for (k = 0; k < b.partes.length; k++) {
      var p = b.partes[k];
      if (p.li) { if (!enLista) { cuerpo.push('</p><ul>'); enLista = true; } else cuerpo.push('</li>'); cuerpo.push('<li>' + s(p, k)); }
      else if (p.li2) cuerpo.push(' ' + s(p, k));
      else { if (enLista) { cuerpo.push('</li></ul><p>'); enLista = false; } cuerpo.push(' ' + s(p, k)); }
    }
    if (enLista) cuerpo.push('</li></ul><p>');
    var et = b.etiqueta && b.etiqueta !== '•' ? '<span class="et">' + esc(b.etiqueta) + '</span>' : (b.etiqueta ? '<span class="et">•</span>' : '');
    h.push('<p>' + et + cuerpo.join('') + '</p>');
    return h.join('').replace(/<p>\s*<\/p>/g, '');
  }
  function pintar() {
    var b = B[st.actual], x = c(b.id), h = [], cn = capDe(b), ic = infoCap(cn);
    var BC = B.filter(function (y) { return capDe(y) === cn; }), k0 = BC.indexOf(b);
    $('titulo').textContent = 'Capítulo ' + cn + '. ' + ic.titulo;
    var mig = [b.sec, b.subsec].filter(Boolean).map(function (t, i, a) { return i === a.length - 1 ? '<b>' + esc(t) + '</b>' : esc(t); }).join(' › ');
    h.push('<div class="hoja"><div class="migas">' + (mig || '<b>Capítulo ' + cn + '. ' + esc(ic.titulo) + '</b>') + '</div>');
    h.push('<article class="pagina"><div class="pnum"><span>Párrafo ' + (k0 + 1) + ' de ' + BC.length + (MULTI ? ' · capítulo ' + cn : '') +
      (b.tipo === 'figura' ? ' · figura ' + esc(b.num) : b.tipo === 'tabla' ? ' · ' + esc((b.rotulo || 'tabla').toLowerCase()) + ' ' + esc(b.num) : '') + '</span><span>' + duracion(b) + '</span></div>');
    var cuerpo = '<div class="texto" id="texto">' + htmlPartes(b) + '</div>';
    if (b.tipo === 'destacado') cuerpo = '<div class="destacado"><div class="tt">' + esc(b.titulo) + '</div>' + cuerpo + '</div>';
    if (b.tipo === 'figura') cuerpo = '<div class="figura"><img src="' + esc(b.img) + '" alt="Figura ' + esc(b.num) + '">' + cuerpo + '</div>';
    if (b.tipo === 'tabla') cuerpo = '<div class="figura tabla">' + cuerpo + '<img src="' + esc(b.img) + '" alt="Tabla ' + esc(b.num) + '"></div>';
    h.push(cuerpo + '</article>');
    h.push('<section class="bloque"><h2>Tu revisión de este párrafo</h2><div class="estado">' +
      '<button id="bOk" class="' + (x.ok ? 'on' : '') + '">' + (x.ok ? 'Revisado, sin cambios ✓' : 'Marcar revisado, sin cambios') + '</button></div></section>');
    h.push('<section class="bloque"><h2>Comentario general</h2><textarea id="tGen" placeholder="Qué cambiarías, qué falta, qué sobra...">' + esc(x.general) + '</textarea></section>');
    h.push('<section class="bloque"><h2>Comentarios sobre partes del texto</h2><div id="marcas">' + marcasHtml(x) + '</div>' +
      '<p class="vacio">Selecciona una parte del texto y pulsa “Comentar lo seleccionado”.</p></section>');
    h.push('<div class="nav"><button id="bAnt"' + (st.actual ? '' : ' disabled') + '>‹ Anterior</button>' +
      '<button id="bSig" class="prim"' + (st.actual < B.length - 1 ? '' : ' disabled') + '>Siguiente ›</button></div></div>');
    $('panel').innerHTML = h.join('');
    $('panel').scrollTop = 0;
    var MAC = L.macros || {};
    $('texto').querySelectorAll('.m').forEach(function (m) {
      try { katex.render(m.textContent, m, { throwOnError: false, macros: MAC }); } catch (e) { }
    });
    $('texto').querySelectorAll('.mdt').forEach(function (m) {
      try { katex.render(m.textContent, m, { throwOnError: false, displayMode: true, macros: MAC }); } catch (e) { }
    });
    $('texto').addEventListener('click', function (ev) {
      var s = ev.target.closest('.s'); if (!s || String(window.getSelection())) return;
      irA(+s.getAttribute('data-k'));
    });
    $('bOk').onclick = function () { x.ok = !x.ok; guardar(); pintarLista(); pintar(); };
    $('tGen').oninput = function () { x.general = this.value; guardar(); pintarLista(); };
    $('bAnt').onclick = function () { ir(st.actual - 1); };
    $('bSig').onclick = function () { ir(st.actual + 1); };
    enlazarMarcas(x);
    resaltar(x);
    cargarAudio();
  }
  function marcasHtml(x) {
    if (!x.marcas.length) return '';
    return x.marcas.map(function (m, i) {
      return '<div class="marca"><q>' + esc(m.cita) + '</q><div class="fila"><textarea data-i="' + i +
        '" placeholder="Tu comentario sobre este fragmento">' + esc(m.texto) + '</textarea><button data-del="' + i + '" aria-label="Borrar">Borrar</button></div></div>';
    }).join('');
  }
  function enlazarMarcas(x) {
    $('marcas').querySelectorAll('textarea').forEach(function (t) {
      t.oninput = function () { x.marcas[+t.getAttribute('data-i')].texto = t.value; guardar(); };
    });
    $('marcas').querySelectorAll('button[data-del]').forEach(function (bt) {
      bt.onclick = function () { x.marcas.splice(+bt.getAttribute('data-del'), 1); guardar(); pintarLista(); $('marcas').innerHTML = marcasHtml(x); enlazarMarcas(x); resaltar(x); };
    });
  }
  // Resalta los fragmentos comentados (CSS Custom Highlight API, si existe).
  function resaltar(x) {
    if (!window.CSS || !CSS.highlights || typeof Highlight === 'undefined') return;
    var cont = $('texto'), nodos = [], txt = '';
    var w = document.createTreeWalker(cont, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) { return n.parentNode.closest('annotation, .katex-mathml') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; }
    });
    while (w.nextNode()) { nodos.push([w.currentNode, txt.length]); txt += w.currentNode.data; }
    var rangos = [];
    x.marcas.forEach(function (m) {
      var i = txt.indexOf(m.cita); if (i < 0) return;
      var r = document.createRange(), j = i + m.cita.length, ok = 0;
      nodos.forEach(function (n) {
        var a = n[1], z = a + n[0].data.length;
        if (!(ok & 1) && i >= a && i <= z) { r.setStart(n[0], i - a); ok |= 1; }
        if (!(ok & 2) && j >= a && j <= z) { r.setEnd(n[0], j - a); ok |= 2; }
      });
      if (ok === 3) rangos.push(r);
    });
    CSS.highlights.set('com', new Highlight(...rangos));
  }

  // ---------------------------------------------------------------- seleccion
  function seleccion() {
    var s = window.getSelection(); if (!s || s.isCollapsed || !$('texto')) return '';
    var r = s.getRangeAt(0); if (!$('texto').contains(r.commonAncestorContainer)) return '';
    return String(s).replace(/\s+/g, ' ').trim();
  }
  document.addEventListener('selectionchange', function () { $('bSel').classList.toggle('oculto', !seleccion()); });
  $('bSel').addEventListener('mousedown', function (e) { e.preventDefault(); });
  $('bSel').onclick = function () {
    var t = seleccion(); if (!t) return;
    var x = c(B[st.actual].id); x.marcas.push({ cita: t, texto: '' }); guardar();
    window.getSelection().removeAllRanges(); $('bSel').classList.add('oculto');
    $('marcas').innerHTML = marcasHtml(x); enlazarMarcas(x); resaltar(x); pintarLista();
    var ts = $('marcas').querySelectorAll('textarea'); var u = ts[ts.length - 1];
    u.scrollIntoView({ block: 'center', behavior: 'smooth' }); u.focus({ preventScroll: true });
  };

  // ---------------------------------------------------------------- audio
  var au = $('au'), quiereSonar = false;
  function duracion(b) {
    var v = voz(); if (!v) return '';
    var d = v.duracion[b.id] / (+st.vel || 1); return '≈ ' + Math.max(1, Math.round(d)) + ' s de audio';
  }
  function fmt(t) { t = Math.max(0, t || 0); return Math.floor(t / 60) + ':' + ('0' + Math.floor(t % 60)).slice(-2); }
  function cargarAudio() {
    var v = voz(); if (!v) { $('reproductor').classList.add('oculto'); return; }
    var src = 'audio/' + v.id + '/' + B[st.actual].id + '.mp3';
    if (au.getAttribute('src') !== src) { au.setAttribute('src', src); au.load(); }
    au.playbackRate = +st.vel || 1;
    if (quiereSonar) sonar();
    actualizar();
  }
  function sonar() {
    au.playbackRate = +st.vel || 1;
    var p = au.play(); quiereSonar = true;
    if (p && p.catch) p.catch(function () { quiereSonar = false; actualizar(); });
  }
  function pausar() { quiereSonar = false; au.pause(); }
  function irA(k) {
    var t = (voz().tiempos[B[st.actual].id] || [])[k]; if (t == null) return;
    au.currentTime = t; sonar();
  }
  function actualizar() {
    $('bPlay').innerHTML = au.paused ? '&#9654;' : '&#10073;&#10073;';
    $('bPlay').setAttribute('aria-label', au.paused ? 'Reproducir' : 'Pausa');
    var d = au.duration || voz().duracion[B[st.actual].id] || 0;
    $('tfill').style.width = d ? (100 * au.currentTime / d) + '%' : '0';
    $('ttexto').textContent = fmt(au.currentTime) + ' / ' + fmt(d);
    var ts = voz().tiempos[B[st.actual].id] || [], k = -1, t = au.currentTime;
    for (var i = 0; i < ts.length; i++) if (t >= ts[i] - 0.05) k = i;
    if (au.paused && t === 0) k = -1;
    var cont = $('texto'); if (!cont) return;
    cont.querySelectorAll('.s.suena').forEach(function (e) { if (+e.getAttribute('data-k') !== k) e.classList.remove('suena'); });
    var e = cont.querySelector('.s[data-k="' + k + '"]');
    if (e && !e.classList.contains('suena')) {
      e.classList.add('suena');
      var r = e.getBoundingClientRect(), pr = $('panel').getBoundingClientRect();
      if (r.bottom > pr.bottom - 20 || r.top < pr.top) e.scrollIntoView({ block: 'center', behavior: 'smooth' });
    }
  }
  ['timeupdate', 'play', 'pause', 'loadedmetadata', 'seeked'].forEach(function (ev) { au.addEventListener(ev, actualizar); });
  au.addEventListener('ended', function () {
    if (st.seguir && st.actual < B.length - 1) { var x = c(B[st.actual].id); quiereSonar = true; ir(st.actual + 1); void x; }
    else { quiereSonar = false; actualizar(); }
  });
  au.addEventListener('error', function () {
    if (!au.getAttribute('src')) return;
    // Si el visor no sirve el archivo como audio, se intenta como blob.
    var src = au.getAttribute('src');
    if (src.indexOf('blob:') === 0) { aviso('No se pudo cargar el audio de este párrafo.'); return; }
    fetch(src).then(function (r) { return r.blob(); }).then(function (bl) {
      au.setAttribute('src', URL.createObjectURL(bl)); au.load(); if (quiereSonar) sonar();
    }).catch(function () { aviso('No se pudo cargar el audio de este párrafo.'); });
  });
  $('bPlay').onclick = function () { if (au.paused) sonar(); else pausar(); };
  $('bPrev').onclick = function () { if (au.currentTime > 3) { au.currentTime = 0; } else ir(st.actual - 1); };
  $('bNext').onclick = function () { ir(st.actual + 1); };
  $('tbar').onclick = function (ev) {
    var r = this.getBoundingClientRect(), d = au.duration; if (!d) return;
    au.currentTime = d * (ev.clientX - r.left) / r.width;
  };
  $('sVoz').innerHTML = L.voces.map(function (v) { return '<option value="' + esc(v.id) + '">' + esc(NOMBRE_VOZ[v.id] || v.id) + '</option>'; }).join('');
  $('sVoz').onchange = function () {
    var t = au.currentTime, ts0 = voz().tiempos[B[st.actual].id] || [], k = 0;
    for (var i = 0; i < ts0.length; i++) if (t >= ts0[i]) k = i;
    var seguia = !au.paused; st.voz = this.value; guardar(); quiereSonar = false; cargarAudio();
    if (seguia && t > 0) { au.addEventListener('loadedmetadata', function f() { au.removeEventListener('loadedmetadata', f); irA(k); }); }
    pintarDur();
  };
  $('sVel').onchange = function () { st.vel = this.value; au.playbackRate = +st.vel; guardar(); pintarDur(); };
  $('cSeguir').onchange = function () { st.seguir = this.checked; guardar(); };
  function pintarDur() { var s = document.querySelector('.pnum span:last-child'); if (s) s.textContent = duracion(B[st.actual]); }

  // ---------------------------------------------------------------- navegacion
  function ir(i) {
    if (i < 0 || i >= B.length) return;
    st.actual = i; st.col[capDe(B[i])] = false; guardar(); pintarLista(); pintar();
    $('lista').classList.remove('abierta');
  }
  $('items').onclick = function (ev) {
    var cap = ev.target.closest('li.cap');
    if (cap) { var n = +cap.getAttribute('data-c'); st.col[n] = !st.col[n]; guardar(); pintarLista(); return; }
    var li = ev.target.closest('li.it'); if (li) { ir(+li.getAttribute('data-i')); }
  };
  $('fEstado').onchange = pintarLista; $('fBuscar').oninput = pintarLista;
  $('bIndice').onclick = function () { $('lista').classList.toggle('abierta'); };
  $('panel').addEventListener('click', function () { $('lista').classList.remove('abierta'); });
  document.addEventListener('keydown', function (ev) {
    if (/TEXTAREA|INPUT|SELECT/.test(ev.target.tagName) || ev.ctrlKey || ev.metaKey || ev.altKey) return;
    if (ev.key === 'ArrowRight') { ir(st.actual + 1); ev.preventDefault(); }
    else if (ev.key === 'ArrowLeft') { ir(st.actual - 1); ev.preventDefault(); }
    else if (ev.key === ' ') { if (au.paused) sonar(); else pausar(); ev.preventDefault(); }
  });

  // ---------------------------------------------------------------- resumen y exportar
  function resumen() {
    pausar();
    var h = ['<div class="hoja"><section class="bloque"><h2>Resumen de tus comentarios</h2><table><tr><th>Párrafo</th><th>Comienza con</th><th>Comentarios</th></tr>'];
    B.forEach(function (b, i) {
      var x = st.com[b.id]; if (!x || !(x.ok || tieneCom(b.id))) return;
      var t = [];
      if (x.ok && !tieneCom(b.id)) t.push('Sin cambios');
      if (x.general.trim()) t.push(esc(x.general));
      x.marcas.forEach(function (m) { t.push('«' + esc(m.cita) + '»: ' + esc(m.texto || '(sin texto)')); });
      h.push('<tr><td class="id" data-i="' + i + '">' + b.id + '</td><td>' + esc(RES[i].slice(0, 70)) + '…</td><td>' + t.join('<br>') + '</td></tr>');
    });
    h.push('</table></section><p><button class="prim" id="bExp2">Generar comentarios para Claude</button></p></div>');
    $('panel').innerHTML = h.join('');
    $('panel').querySelectorAll('td.id').forEach(function (td) { td.onclick = function () { ir(+td.getAttribute('data-i')); }; });
    $('bExp2').onclick = exportar;
  }
  function exportar() {
    pausar();
    var Lx = [], n = B.filter(function (b) { return revisado(b.id); }).length;
    Lx.push('COMENTARIOS DEL LECTOR - ' + CAPS.map(function (c) { return 'Capitulo ' + c.num + ' (' + c.titulo + ')'; }).join(', '));
    Lx.push('Generado: ' + new Date().toLocaleString());
    if (L.version) Lx.push('Version del lector: ' + L.version);
    Lx.push('Revisados: ' + n + ' de ' + B.length + ' parrafos');
    Lx.push('');
    var datos = { capitulos: CAPS.map(function (c) { return c.num; }), generado: new Date().toISOString(), parrafos: {} };
    B.forEach(function (b, i) {
      var x = st.com[b.id]; if (!x || !(x.ok || tieneCom(b.id))) return;
      Lx.push('[' + b.id + '] ' + (b.subsec || b.sec || ('Inicio del capitulo ' + capDe(b))) + ' -- ' + (tieneCom(b.id) ? 'CON COMENTARIOS' : 'SIN CAMBIOS'));
      Lx.push('  Comienza: "' + RES[i].slice(0, 90) + '..."');
      if (x.general.trim()) Lx.push('  General: ' + x.general.trim().replace(/\n/g, '\n    '));
      x.marcas.forEach(function (m) { Lx.push('  Sobre "' + m.cita + '": ' + (m.texto.trim() || '(sin texto)').replace(/\n/g, '\n    ')); });
      Lx.push('');
      datos.parrafos[b.id] = { ok: !!x.ok, general: x.general, marcas: x.marcas, inicio: RES[i].slice(0, 90) };
    });
    Lx.push(MARCA); Lx.push(JSON.stringify(datos, null, 1));
    var contenido = Lx.join('\n'), nombre = 'comentarios_cap' + CAPS.map(function (c) { return c.num; }).join('-') + '.txt';
    $('panel').innerHTML = '<div class="hoja"><section class="bloque"><h2>Comentarios para Claude</h2>' +
      '<p>Copia el texto y pégalo en el chat. Si abriste la app localmente, también puedes descargarlo.</p>' +
      '<p class="estado"><button class="prim" id="bCopiar">Copiar</button><button id="bDesc">Descargar .txt</button></p>' +
      '<textarea id="tExp" readonly style="min-height:55vh">' + esc(contenido) + '</textarea></section></div>';
    $('bCopiar').onclick = function () {
      var ta = $('tExp');
      function manual() { ta.focus(); ta.select(); aviso('Texto seleccionado: cópialo con Ctrl+C o manteniendo presionado.'); }
      try { navigator.clipboard.writeText(contenido).then(function () { aviso('Copiado. Pégalo en el chat con Claude.'); }, manual); }
      catch (e) { manual(); }
    };
    $('bDesc').onclick = function () {
      try {
        var a = document.createElement('a');
        a.href = URL.createObjectURL(new Blob([contenido], { type: 'text/plain;charset=utf-8' })); a.download = nombre;
        document.body.appendChild(a); a.click(); a.remove();
        aviso('Si no se descargó (en el artifact está bloqueado), usa Copiar.');
      } catch (e) { aviso('No se pudo descargar: usa Copiar.'); }
    };
  }
  function importar(file) {
    var fr = new FileReader();
    fr.onload = function () {
      try {
        var t = String(fr.result), i = t.indexOf(MARCA);
        var d = JSON.parse(i >= 0 ? t.slice(i + MARCA.length) : t);
        Object.keys(d.parrafos || {}).forEach(function (id) {
          var x = d.parrafos[id]; st.com[id] = { ok: !!x.ok, general: x.general || '', marcas: x.marcas || [] };
        });
        guardar(); pintarLista(); pintar(); aviso('Comentarios importados.');
      } catch (e) { aviso('No pude leer ese archivo.'); }
    };
    fr.readAsText(file);
  }
  var tAviso;
  function aviso(m) { var a = $('aviso'); a.textContent = m; a.classList.remove('oculto'); clearTimeout(tAviso); tAviso = setTimeout(function () { a.classList.add('oculto'); }, 3500); }

  // ---------------------------------------------------------------- inicio
  cargar();
  if (!st.com || typeof st.com !== 'object') st.com = {};
  if (!st.col || typeof st.col !== 'object') {
    st.col = {}; CAPS.forEach(function (c) { st.col[c.num] = !!c.colapsado; });
  }
  if (st.actual < 0 || st.actual >= B.length) {
    st.actual = 0;
    for (var i0 = 0; i0 < B.length; i0++) if (!st.col[capDe(B[i0])]) { st.actual = i0; break; }
  }
  if (!L.voces.some(function (v) { return v.id === st.voz; })) st.voz = (L.voces[0] || {}).id || '';
  $('sVoz').value = st.voz; $('sVel').value = st.vel; $('cSeguir').checked = st.seguir !== false;
  document.title = MULTI ? 'Lector de la tesis' : 'Lector cap. ' + CAPS[0].num;
  $('bResumen').onclick = resumen; $('bExport').onclick = exportar;
  $('fImport').onchange = function () { if (this.files[0]) importar(this.files[0]); this.value = ''; };
  pintarLista(); pintar();
  if (!hayStorage) aviso('Este navegador no guarda el avance: genera los comentarios antes de cerrar.');
})();
