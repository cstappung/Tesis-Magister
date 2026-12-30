#!/usr/bin/env python3
"""Genera el lector parrafo a parrafo de un capitulo de la tesis.

Uso:
  python3 generar.py --tex capitulos/cap1_introduccion.tex --cap 1 \
      --aux BUILD/main.aux --bib Tesis.bib --figs . \
      --voz kokoro:DIR_KOKORO:ef_dora --voz piper:RUTA.onnx --out DIR_SALIDA

Escribe en DIR_SALIDA: datos.js (bloques, frases y tiempos), audio/<voz>/bNN.mp3
e img/*.png (figuras). La app (index.html, lector.js, lector.css, vendor/) se copia
aparte. Motores: Kokoro-82M (kokoro-onnx, mas natural) y Piper (VITS).
"""
import argparse, glob, html, json, os, re, shutil, subprocess, tempfile, wave

# --------------------------------------------------------------------------- LaTeX basico
ACC = {"'": '\u0301', '`': '\u0300', '^': '\u0302', '"': '\u0308', '~': '\u0303'}


def acentos(s):
    s = re.sub(r"\\([`'^\"~])\{?\\?([A-Za-z])\}?",
               lambda m: __import__('unicodedata').normalize('NFC', ('i' if m.group(2) == 'i' else m.group(2)) + ACC[m.group(1)]), s)
    return s.replace('\\textquestiondown', '¿').replace('\\textexclamdown', '¡')


def sin_comentarios(s):
    return '\n'.join(re.sub(r'(?<!\\)%.*$', '', l) for l in s.split('\n'))


def arg(s, i):
    """Devuelve (contenido, fin) del grupo {...} que empieza en s[i] == '{'."""
    assert s[i] == '{', s[i:i + 20]
    d, j = 0, i
    while j < len(s):
        if s[j] == '{' and s[j - 1] != '\\':
            d += 1
        elif s[j] == '}' and s[j - 1] != '\\':
            d -= 1
            if d == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError('llave sin cerrar')


def reemplazar_cmd(s, cmd, n, f):
    """Reemplaza \\cmd{a1}..{an} (y \\cmd[opt]{..}) por f(args)."""
    out, i, pat = [], 0, '\\' + cmd
    while True:
        k = s.find(pat, i)
        if k < 0:
            out.append(s[i:]); break
        j = k + len(pat)
        if j < len(s) and (s[j].isalpha()):
            out.append(s[i:j]); i = j; continue
        out.append(s[i:k])
        if j < len(s) and s[j] == '[':
            j = s.index(']', j) + 1
        args = []
        for _ in range(n):
            while s[j] == ' ':
                j += 1
            a, j = arg(s, j); args.append(a)
        out.append(f(*args)); i = j
    return ''.join(out)


# --------------------------------------------------------------------------- referencias
def leer_aux(path):
    lab = {}
    for m in re.finditer(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}', open(path, encoding='utf8', errors='ignore').read()):
        lab[m.group(1)] = m.group(2)
    return lab


def leer_bib(path):
    bib = {}
    txt = open(path, encoding='utf8').read()
    for m in re.finditer(r'@\w+\{([^,]+),(.*?)\n\}', txt, re.S):
        key, body = m.group(1).strip(), m.group(2)
        au = re.search(r'author\s*=\s*\{(.*?)\},?\s*\n', body, re.S)
        yr = re.search(r'year\s*=\s*\{?(\d{4})', body)
        autores = []
        if au:
            for a in re.split(r'\s+and\s+', au.group(1).replace('\n', ' ')):
                a = acentos(a.strip().strip('{}'))
                autores.append(a.split(',')[0].strip() if ',' in a else a.split()[-1])
        if 'IEEE' in key and not autores:
            autores = ['IEEE']
        if not autores:
            org = re.search(r'(?:institution|organization)\s*=\s*\{(.*?)\}', body)
            autores = [org.group(1) if org else key]
        bib[key] = (autores, yr.group(1) if yr else 's.f.')
    return bib


def nombre_cita(key, bib):
    a, y = bib.get(key, ([key], ''))
    if len(a) > 1 and a[-1].strip() == 'others':
        a = [a[0], '', '']
    if len(a) == 1:
        n = a[0]
    elif len(a) == 2:
        n = a[0] + ' y ' + a[1]
    else:
        n = a[0] + ' et al.'
    return n.replace('{', '').replace('}', ''), y


def nombre_hablado(key, bib):
    a, _ = bib.get(key, ([key], ''))
    a = [x.replace('{', '').replace('}', '') for x in a]
    if len(a) > 1 and a[-1].strip() == 'others':
        a = [a[0], '', '']
    if len(a) == 1:
        return a[0]
    if len(a) == 2:
        return a[0] + ' y ' + a[1]
    return a[0] + ' y colaboradores'


# --------------------------------------------------------------------------- unidades
UN = {'watt': ('W', 'vatios'), 'volt': ('V', 'voltios'), 'ampere': ('A', 'amperios'), 'hertz': ('Hz', 'hercios'),
      'second': ('s', 'segundos'), 'ohm': ('Ω', 'ohmios'), 'byte': ('B', 'bytes'), 'joule': ('J', 'julios'),
      'minute': ('min', 'minutos'), 'radian': ('rad', 'radianes'), 'henry': ('H', 'henrios'),
      'farad': ('F', 'faradios')}
PR = {'kilo': ('k', 'kilo'), 'mega': ('M', 'mega'), 'milli': ('m', 'mili'), 'micro': ('µ', 'micro'),
      'tera': ('T', 'tera'), 'giga': ('G', 'giga'), 'nano': ('n', 'nano')}


def unidad(u, hablar):
    toks = re.findall(r'\\(\w+)', u)
    s, p = '', ''
    for t in toks:
        if t in PR:
            p = PR[t][1 if hablar else 0]
        elif t in UN:
            s += (' ' if hablar and s else '') + p + UN[t][1 if hablar else 0]; p = ''
        elif t == 'per':
            s += ' por ' if hablar else '/'
    return s


def si_en_mate(s, hablar):
    """Reemplaza \\SI{v}{u} dentro de $...$ por texto que KaTeX o la voz entienden."""
    def f(m):
        if hablar:
            r = lambda v, u: r'\mathrm{ %s %s }' % (numero_hablado(v), unidad(u, True))
        else:
            r = lambda v, u: r'%s\,\mathrm{%s}' % (v, unidad(u, False).replace('µ', r'\mu ').replace('Ω', r'\Omega'))
        t = reemplazar_cmd(m.group(1), 'SI', 2, r)
        t = reemplazar_cmd(t, 'ang', 1, (lambda v: r'%s \mathrm{ grados }' % numero_hablado(v)) if hablar else (lambda v: r'%s^{\circ}' % v))
        return '$' + t + '$'
    return re.sub(r'\$([^$]*\\(?:SI|ang)\{[^$]*)\$', f, s)


def numero_hablado(v):
    return v.replace('.', ',')


# --------------------------------------------------------------------------- matematica hablada
HABLADO = {
    'varphi': 'fi', 'phi': 'fi', 'gamma': 'gama', 'alpha': 'alfa', 'rho': 'ro', 'varepsilon': 'épsilon', 'epsilon': 'épsilon',
    'Delta': 'delta', 'psi': 'psi', 'ell': 'ele', 'infty': 'infinito', 'partial': 'derivada parcial de', 'sum': 'suma de',
    # macros de la tesis
    'bgam': 'gama', 'dgam': 'delta gama', 'vx': 'equis', 'vxr': 'equis asterisco', 'vxe': 'equis e', 'vr': 'erre', 'vt': 'te', 've': 'e',
    'mJ': 'jota', 'mQ': 'cu', 'mW': 'doble u', 'mI': 'i', 'mBt': 'be te', 'mBe': 'be e', 'Nset': 'ene', 'ITDD': 'TDD', 'Vdc': 've de ce',
    'Pcond': 'pe de conducción', 'Psw': 'pe de conmutación', 'Ptot': 'pe total', 'Icond': 'i de conducción', 'Inom': 'i nominal',
    'rds': 'erre de ese', 'Eon': 'e de encendido', 'Eoff': 'e de apagado', 'epsep': 'épsilon de separación', 'fres': 'efe de resonancia',
    'fsw': 'efe de conmutación', 'sgn': 'signo de', 'diag': 'diagonal de',
    # operadores
    'approx': 'aproximadamente', 'pm': 'más menos', 'times': 'por', 'cdot': 'por', 'ge': 'mayor o igual que', 'geq': 'mayor o igual que',
    'le': 'menor o igual que', 'leq': 'menor o igual que', 'preceq': 'menor o igual que', 'succeq': 'mayor o igual que', 'propto': 'proporcional a', 'in': 'en', 'to': 'a', 'gets': 'pasa a',
    'dots': 'hasta', 'ldots': 'hasta', 'cdots': 'hasta', 'sin': 'seno de', 'cos': 'coseno de', 'ln': 'logaritmo de',
    'max': 'máximo', 'min': 'mínimo', 'ast': 'asterisco', 'star': 'asterisco', 'quad': ', ', 'qquad': ', ',
    'left': '', 'right': '', 'big': '', 'Big': '', 'bigl': '', 'bigr': '', 'mathcal': '', 'mathbb': '', 'text': '', 'tfrac': '', 'hat': ''}


def mate_hablada(m):
    m = re.sub(r'\\left\[\\begin\{smallmatrix\}.*?\\end\{smallmatrix\}\\right\]', ' por bloques ', m)
    m = re.sub(r'\\[,;!:| ]', ' ', m).replace('\\%', ' por ciento ')
    m = re.sub(r'\^\s*\{?\s*(\\(?:max|min|ast|star))\b\s*\}?', r' \1 ', m)
    m = re.sub(r'\\mathrm\{([^}]*)\}', r'\1', m)
    m = re.sub(r'\\(?:boldsymbol|mathbf|bm)\{([^}]*)\}', r'\1', m)
    m = re.sub(r'\\([A-Za-z]+)', lambda x: ' ' + HABLADO.get(x.group(1), x.group(1)) + ' ', m)
    for pot, voz in (('2', 'al cuadrado'), ('3', 'al cubo'), ('T', 'transpuesta'), ('0', 'cero')):
        m = re.sub(r'\^\s*(?:\{\s*%s\s*\}|%s)' % (pot, pot), ' ' + voz + ' ', m)
    m = re.sub(r'_\{?([A-Za-z]+)\}?', lambda x: ' ' + ' '.join(x.group(1)) + ' ', m)
    m = re.sub(r'\^', ' a la ', m).replace('_', ' ').replace('|', ' ').replace("'", ' prima ')
    m = re.sub(r'[{}\[\]]', ' ', m)
    m = re.sub(r'(?<![\w)])-(\d)', r' menos \1', m)
    m = re.sub(r'(?<![\w)])\+(\d)', r' más \1', m)
    m = re.sub(r'(?<=[\w)])\s*\+\s*(?=\w)', ' más ', m)
    m = re.sub(r'(?<=[\w)])\s*-\s*(?=\w)', ' menos ', m)
    m = m.replace('<', ' menor que ').replace('>', ' mayor que ').replace('=', ' igual a ')
    m = re.sub(r'(?<!\d),|,(?!\d)', ', ', m.replace('/', ' sobre ')).replace('(', ' ').replace(')', ' ')
    m = re.sub(r'\b(\d+)\.(\d+)', r'\1,\2', m)
    return re.sub(r'\s+', ' ', m).strip()


# --------------------------------------------------------------------------- siglas habladas
SIGLAS = [
    ('RT-OPP', 'erre te, o pe pe'), ('H6-GDPWM', 'hache seis, ge de pe uve doble eme'), ('OPAL-RT', 'Opal erre te'),
    ('OP4510', 'o pe cuarenta y cinco diez'), ('IEEE', 'i triple e'), ('T-Type', 'ti taip'),
    ('MOSFET', 'mósfet'), ('MATLAB', 'Mátlab'), ('OPP', 'o pe pe'), ('TDD', 'te de de'), ('LUT', 'lut'),
    ('NPC', 'ene pe ce'), ('SiC', 'carburo de silicio'), ('IGBT', 'i ge be te'), ('IGCT', 'i ge ce te'),
    ('SHE', 'ese hache e'), ('SHC', 'ese hache ce'), ('LCL', 'ele ce ele'), ('PWM', 'pe uve doble eme'),
    ('PLL', 'pe ele ele'), ('FPGA', 'efe pe ge a'), ('drivers', 'dráivers'), ('driver', 'dráiver'), ('gate', 'gueit'), ('ready', 'redi'), ('fault', 'folt'), ('press-fit', 'pres fit'), ('PecLab', 'Peclab'), ('dq', 'de cu'), ('SQP', 'ese cu pe'), ('GN', 'ge ene'), ('OE', 'objetivo específico '),
    ('Ipopt', 'ai-pop-ti'), ('SPEC', 'spec'), ('SI', 'ese i'),
]


def siglas_habladas(t):
    t = re.sub(r'carburo de silicio \(SiC\)', 'carburo de silicio', t)
    t = re.sub(r'(?<!de )(?<!con )\bSiC\b', 'de carburo de silicio', t)
    for a, b in SIGLAS:
        t = re.sub(r'(?<![\wáéíóú-])' + re.escape(a) + r'(?![\w-])', b, t)
    return t


# --------------------------------------------------------------------------- conversion de una frase
DISP = r'\\begin\{(equation\*?|align\*?)\}(.*?)\\end\{\1\}'


def sin_subeq(s):
    return re.sub(r'\\(?:begin|end)\{subequations\}(?:\\label\{[^}]*\})?', ' ', s)


def ecuacion_html(env, cuerpo, lab):
    lb = re.search(r'\\label\{([^}]*)\}', cuerpo)
    num = '(%s)' % lab.get(lb.group(1), '?') if lb and not env.endswith('*') else ''
    cuerpo = re.sub(r'\\label\{[^}]*\}', '', cuerpo).strip()
    if env.startswith('align'):
        cuerpo = '\\begin{aligned}' + cuerpo + '\\end{aligned}'
    return '<span class="md"><span class="mdt">%s</span><span class="mdn">%s</span></span>' % (
        html.escape(cuerpo, quote=False), num)


def a_html(s, lab, bib):
    s = sin_subeq(s)
    s = si_en_mate(s, False)
    disp = []
    s = re.sub(DISP, lambda m: disp.append(ecuacion_html(m.group(1), m.group(2), lab)) or '\u0003%d\u0003' % (len(disp) - 1),
               s, flags=re.S)
    maths = []
    s = re.sub(r'\$([^$]+)\$', lambda m: maths.append(m.group(1)) or '\u0000%d\u0000' % (len(maths) - 1), s)
    s = acentos(s)
    s = html.escape(s, quote=False)
    s = reemplazar_cmd(s, 'todo', 1, lambda a: '<span class="todo">[PENDIENTE: %s]</span>' % a)
    s = reemplazar_cmd(s, 'SIrange', 3, lambda a, b, u: '%s–%s&nbsp;%s' % (a, b, unidad(u, False)))
    s = reemplazar_cmd(s, 'SI', 2, lambda v, u: '%s&nbsp;%s' % (v, unidad(u, False)))
    s = reemplazar_cmd(s, 'ang', 1, lambda v: '%s°' % v.replace('-', '−'))
    s = reemplazar_cmd(s, 'citeA', 1, lambda k: '; '.join('%s (%s)' % nombre_cita(x.strip(), bib) for x in k.split(',')))
    s = reemplazar_cmd(s, 'cite', 1, lambda k: '<span class="cita">(' + '; '.join(
        '%s, %s' % nombre_cita(x.strip(), bib) for x in k.split(',')) + ')</span>')
    s = reemplazar_cmd(s, 'eqref', 1, lambda k: '(%s)' % lab.get(k, '?'))
    s = reemplazar_cmd(s, 'ref', 1, lambda k: lab.get(k, '?'))
    s = reemplazar_cmd(s, 'label', 1, lambda k: '')
    s = reemplazar_cmd(s, 'textit', 1, lambda a: '<i>%s</i>' % a)
    s = reemplazar_cmd(s, 'emph', 1, lambda a: '<i>%s</i>' % a)
    s = reemplazar_cmd(s, 'textbf', 1, lambda a: '<b>%s</b>' % a)
    s = reemplazar_cmd(s, 'paragraph', 1, lambda a: '<b>%s.</b>' % a)
    s = s.replace('---', '—').replace('--', '–').replace('``', '“').replace("''", '”').replace('~', '&nbsp;')
    s = s.replace('\\%', '%').replace('\\,', '&thinsp;').replace('\\\\', ' ')
    s = re.sub(r'\u0000(\d+)\u0000', lambda m: '<span class="m">%s</span>' % html.escape(maths[int(m.group(1))]), s)
    s = re.sub(r'\s+', ' ', s).strip()
    return re.sub(r'\u0003(\d+)\u0003', lambda m: disp[int(m.group(1))], s)


def a_voz(s, lab, bib):
    s = re.sub(DISP, ' ', sin_subeq(s), flags=re.S)
    s = si_en_mate(s, True)
    maths = []
    s = re.sub(r'\$([^$]+)\$', lambda m: maths.append(m.group(1)) or '\u0000%d\u0000' % (len(maths) - 1), s)
    s = acentos(s)
    s = reemplazar_cmd(s, 'todo', 1, lambda a: '')
    s = re.sub(r'entre\s+\\SIrange', r'\\SIrange', s)
    s = reemplazar_cmd(s, 'SIrange', 3, lambda a, b, u: 'entre %s y %s %s' % (numero_hablado(a), numero_hablado(b), unidad(u, True)))
    s = reemplazar_cmd(s, 'SI', 2, lambda v, u: '%s %s' % (numero_hablado(v), unidad(u, True)))
    s = reemplazar_cmd(s, 'ang', 1, lambda v: '%s grados' % numero_hablado(v).replace('-', 'menos '))
    s = reemplazar_cmd(s, 'citeA', 1, lambda k: ' y '.join(nombre_hablado(x.strip(), bib) for x in k.split(',')))
    s = re.sub(r'\s*\\cite\{[^}]*\}', '', s)
    s = reemplazar_cmd(s, 'eqref', 1, lambda k: 'la ecuación %s' % lab.get(k, ''))
    s = re.sub(r'(problema|nivel|estructura|signo|totales|fundamental) la ecuación', r'\1 de la ecuación', s)
    s = reemplazar_cmd(s, 'ref', 1, lambda k: lab.get(k, '').replace('.', ' punto '))
    s = reemplazar_cmd(s, 'label', 1, lambda k: '')
    for c in ('textit', 'emph', 'textbf'):
        s = reemplazar_cmd(s, c, 1, lambda a: a)
    s = reemplazar_cmd(s, 'paragraph', 1, lambda a: a + '. ')
    s = s.replace('---', ', ').replace('--', ' ').replace('``', '').replace("''", '').replace('~', ' ')
    s = re.sub(r'(\d+(?:\.\d+)?)\\%', lambda m: numero_hablado(m.group(1)) + ' por ciento', s)
    s = s.replace('\\%', ' por ciento').replace('\\,', ' ').replace('\\\\', ' ')
    s = re.sub(r'\u0000(\d+)\u0000', lambda m: mate_hablada(maths[int(m.group(1))]), s)
    s = re.sub(r'\b(\d+)\.(\d+)\b', r'\1,\2', s)
    s = re.sub(r'\(\s*\)', '', s)
    s = siglas_habladas(s)
    s = re.sub(r'\(([^()]*)\)', r', \1,', s)  # parentesis: pausa breve
    s = re.sub(r'\s+([,.;:])', r'\1', s)
    s = re.sub(r',\s*,', ',', s)
    s = re.sub(r',\s*([.;:])', r'\1', s)
    return re.sub(r'\s+', ' ', s).strip(' ,')


def frases(s):
    """Divide un texto LaTeX en frases, sin cortar matematicas ni grupos."""
    maths = []
    t = re.sub(DISP, lambda m: maths.append(m.group(0)) or '\u0001%d\u0001' % (len(maths) - 1), s, flags=re.S)
    t = re.sub(r'\$[^$]+\$', lambda m: maths.append(m.group(0)) or '\u0001%d\u0001' % (len(maths) - 1), t)
    partes = re.split(r'(?<=[.?!])\s+(?=[A-ZÁÉÍÓÚÑ¿\\(\u0001])', t)
    out = []
    for p in partes:
        p = re.sub(r'\u0001(\d+)\u0001', lambda m: maths[int(m.group(1))], p).strip()
        if not p:
            continue
        if out and p.count('{') != p.count('}'):
            out[-1] += ' ' + p
        elif out and out[-1].count('{') != out[-1].count('}'):
            out[-1] += ' ' + p
        else:
            out.append(p)
    return out


# --------------------------------------------------------------------------- bloques del capitulo
def etiquetas_lista(opts, n):
    roman = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii']
    if 'roman' in opts:
        return ['(%s)' % roman[k] for k in range(n)]
    m = re.search(r'label=\\textbf\{(\w+)\\arabic\*\.\}', opts)
    if m:
        return ['%s%d.' % (m.group(1), k + 1) for k in range(n)]
    return ['%d.' % (k + 1) for k in range(n)]


def items_de(cuerpo):
    partes = re.split(r'\\item\s*', cuerpo)
    return [p.strip() for p in partes[1:]]


def bloques_capitulo(tex, cap, lab):
    tex = sin_comentarios(tex)
    tex = tex.replace('\\begin{proof}\n', '\\textbf{Demostración.} ').replace('\\end{proof}', '').replace('\\medskip', '')
    bloques, sec, subsec = [], '', ''
    nsec, nsub = 0, 0
    i = 0
    buf = []

    def cerrar_parrafo():
        txt = ' '.join(x.strip() for x in buf).strip()
        buf.clear()
        if txt:
            bloques.append({'tipo': 'p', 'sec': sec, 'subsec': subsec, 'tex': txt})

    lineas = tex.split('\n')
    while i < len(lineas):
        l = lineas[i]
        st = l.strip()
        if re.match(r'\\(sub)?section', st): st = re.sub(r'\\(?:textit|emph|textbf)\{([^{}]*)\}', r'\1', st)
        m = re.match(r'\\(section|subsection)\*?\{([^}]*)\}', st)
        if m:
            cerrar_parrafo()
            titulo = acentos(m.group(2)).replace('~', ' ')
            if m.group(1) == 'section':
                nsec += 1; nsub = 0
                sec = '%d.%d %s' % (cap, nsec, titulo); subsec = ''
            else:
                nsub += 1
                subsec = '%d.%d.%d %s' % (cap, nsec, nsub, titulo)
            i += 1; continue
        m = re.match(r'\\begin\{(figure|table|algorithm|proposicion|destacado|enumerate|itemize|description)\}(\[[^\]]*\])?(\[[^\]]*\])?', st)
        if m:
            cerrar_parrafo()
            env = m.group(1)
            j, prof, cuerpo = i, 0, []
            while True:
                lj = lineas[j]
                prof += lj.count('\\begin{%s}' % env) - lj.count('\\end{%s}' % env)
                cuerpo.append(lj)
                if prof == 0:
                    break
                j += 1
            cuerpo = '\n'.join(cuerpo)
            inner = cuerpo[cuerpo.index(st) + len(st):cuerpo.rindex('\\end{%s}' % env)]
            if env == 'figure':
                img = re.search(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}', inner).group(1)
                k = inner.index('\\caption')
                k2 = inner.index('{', inner.index(']', k) if inner[k + 8] == '[' else k)
                cap_txt, _ = arg(inner, k2)
                lb = re.search(r'\\label\{([^}]*)\}', inner)
                bloques.append({'tipo': 'figura', 'sec': sec, 'subsec': subsec, 'img': img,
                                'num': lab.get(lb.group(1), '') if lb else '', 'tex': cap_txt.strip()})
            elif env == 'table':
                k = inner.index('\\caption')
                k2 = inner.index('{', inner.index(']', k) if inner[k + 8] == '[' else k)
                cap_txt, fin = arg(inner, k2)
                lb = re.search(r'\\label\{([^}]*)\}', inner)
                cuerpo_t = inner[:k] + inner[fin:]
                cuerpo_t = re.sub(r'\\label\{[^}]*\}|\\centering', '', cuerpo_t).strip()
                bloques.append({'tipo': 'tabla', 'sec': sec, 'subsec': subsec, 'tabular': cuerpo_t,
                                'lab': lb.group(1) if lb else '', 'num': lab.get(lb.group(1), '') if lb else '',
                                'tex': cap_txt.strip()})
            elif env == 'algorithm':
                cap_txt, fin = arg(inner, inner.index('{', inner.index('\\caption')))
                lb = re.search(r'\\label\{([^}]*)\}', inner)
                bloques.append({'tipo': 'tabla', 'rotulo': 'Algoritmo', 'sec': sec, 'subsec': subsec,
                                'tabular': inner[inner.index('\\begin{algorithmic}'):].strip(),
                                'num': lab.get(lb.group(1), '') if lb else '', 'tex': cap_txt.strip()})
            elif env == 'proposicion':
                lb = re.search(r'\\label\{([^}]*)\}', st + inner)
                bloques.append({'tipo': 'destacado', 'sec': sec, 'subsec': subsec,
                                'titulo': 'Proposición %s.' % (lab.get(lb.group(1), '') if lb else ''),
                                'tex': re.sub(r'\\label\{[^}]*\}', '', inner).strip()})
            elif env == 'destacado':
                titulo = (m.group(2) or '[]')[1:-1]
                bloques.append({'tipo': 'destacado', 'sec': sec, 'subsec': subsec, 'titulo': acentos(titulo),
                                'tex': inner.strip()})
            elif env == 'description':
                partes_d = re.split(r'\\item\[([^\]]*)\]\s*', inner)
                for et, it in zip(partes_d[1::2], partes_d[2::2]):
                    bloques.append({'tipo': 'item', 'sec': sec, 'subsec': subsec, 'etiqueta': '•',
                                    'tex': '\\textbf{%s.} ' % et.strip() + re.sub(r'\s+', ' ', it).strip()})
            else:
                opts = (m.group(2) or '')
                its = items_de(inner)
                for et, it in zip(etiquetas_lista(opts, len(its)) if env == 'enumerate' else ['•'] * len(its), its):
                    bloques.append({'tipo': 'item', 'sec': sec, 'subsec': subsec, 'etiqueta': et,
                                    'tex': re.sub(r'\s+', ' ', it)})
            i = j + 1; continue
        if not st:
            cerrar_parrafo()
        else:
            buf.append(st)
        i += 1
    cerrar_parrafo()
    return bloques


PREAMBULO_TABLA = r'''\documentclass[border=5pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{times}
\usepackage{amsmath,amssymb,bm}
\usepackage{booktabs,multirow,makecell,array}
\usepackage{siunitx}
\usepackage[table]{xcolor}
\setlength{\textwidth}{15cm}
\usepackage{algpseudocode,varwidth}
'''


def imagen_tabla(tabular, main_tex, destino, bib=None, lab=None):
    """Compila la tabla sola (sin titulo) y la deja como PNG."""
    import tempfile
    macros = ''
    if main_tex and os.path.exists(main_tex):
        macros = '\n'.join(l for l in open(main_tex, encoding='utf8').read().split('\n')
                           if (l.startswith(('\\newcommand', '\\algrenewcommand')) and '\\todo' not in l) or l.startswith('\\definecolor'))
    if bib is not None:
        tabular = reemplazar_cmd(tabular, 'citeA', 1, lambda k: '; '.join('%s (%s)' % nombre_cita(x.strip(), bib) for x in k.split(',')))
        tabular = reemplazar_cmd(tabular, 'cite', 1, lambda k: '(' + '; '.join('%s, %s' % nombre_cita(x.strip(), bib) for x in k.split(',')) + ')')
    if lab:
        tabular = reemplazar_cmd(tabular, 'eqref', 1, lambda k: '(%s)' % lab.get(k, '?'))
        tabular = reemplazar_cmd(tabular, 'ref', 1, lambda k: lab.get(k, '?'))
    d = tempfile.mkdtemp()
    open(os.path.join(d, 't.tex'), 'w', encoding='utf8').write(
        PREAMBULO_TABLA + macros + '\n\\begin{document}\n' +
        ('\\begin{varwidth}{\\textwidth}%s\\end{varwidth}' % tabular if 'algorithmic' in tabular else tabular) + '\n\\end{document}\n')
    subprocess.run(['pdflatex', '-interaction=nonstopmode', 't.tex'], cwd=d, stdout=subprocess.DEVNULL)
    subprocess.run(['pdftocairo', '-png', '-r', '260', '-singlefile', os.path.join(d, 't.pdf'), destino], check=True)
    shutil.rmtree(d)


def partes_de(b, lab, bib):
    """Frases de un bloque: [{html, voz, li}] (li: frase dentro de una lista interna)."""
    tex = b['tex']
    out = []
    m = re.search(r'\\begin\{itemize\}(\[[^\]]*\])?(.*?)\\end\{itemize\}', tex, re.S)
    previo, items, posterior = tex, [], ''
    if m:
        previo, posterior = tex[:m.start()], tex[m.end():]
        items = items_de(m.group(2))
    for f in frases(re.sub(r'\s+', ' ', previo).strip()):
        out.append({'html': a_html(f, lab, bib), 'voz': a_voz(f, lab, bib), 'li': False})
    for it in items:
        for k, f in enumerate(frases(re.sub(r'\s+', ' ', it))):
            out.append({'html': a_html(f, lab, bib), 'voz': a_voz(f, lab, bib), 'li': k == 0, 'li2': k > 0})
    for f in frases(re.sub(r'\s+', ' ', posterior).strip()):
        out.append({'html': a_html(f, lab, bib), 'voz': a_voz(f, lab, bib), 'li': False})
    return [p for p in out if p['html']]


# --------------------------------------------------------------------------- audio
class VozPiper:
    """Voz Piper (VITS): modelo .onnx con su .onnx.json al lado."""
    def __init__(self, onnx):
        from piper import PiperVoice
        self.v = PiperVoice.load(onnx)
        self.id = os.path.splitext(os.path.basename(onnx))[0]

    def sintetizar(self, texto):
        from piper import SynthesisConfig
        pcm, sr = b'', 22050
        for ch in self.v.synthesize(texto, SynthesisConfig(length_scale=1.0)):
            pcm += ch.audio_int16_bytes; sr = ch.sample_rate
        return pcm, sr


class VozKokoro:
    """Voz Kokoro-82M (kokoro-onnx): carpeta con kokoro-v1.0.onnx y voices-v1.0.bin."""
    _modelos = {}

    def __init__(self, carpeta, voz, velocidad=1.0):
        from kokoro_onnx import Kokoro
        if carpeta not in self._modelos:
            self._modelos[carpeta] = Kokoro(os.path.join(carpeta, 'kokoro-v1.0.onnx'),
                                            os.path.join(carpeta, 'voices-v1.0.bin'))
        self.k, self.voz, self.vel = self._modelos[carpeta], voz, velocidad
        self.id = 'kokoro-' + voz

    def sintetizar(self, texto):
        import numpy as np
        a, sr = self.k.create(texto, voice=self.voz, speed=self.vel, lang='es')
        return (np.clip(a, -1, 1) * 32767).astype('<i2').tobytes(), sr


def cargar_voz(spec):
    """'piper:RUTA.onnx' o 'kokoro:CARPETA:voz' (voces en castellano: ef_dora, em_alex, em_santa)."""
    motor, resto = spec.split(':', 1)
    if motor == 'piper':
        return VozPiper(resto)
    if motor == 'kokoro':
        carpeta, voz = resto.rsplit(':', 1)
        return VozKokoro(carpeta, voz)
    raise ValueError('motor desconocido: ' + motor)


def audio_bloque(voz, textos, destino):
    """Concatena las frases con pausas; devuelve el instante de inicio de cada una (s)."""
    t0, pcm, sr = [], b'', 22050
    for k, t in enumerate(textos):
        if not t.strip():
            t0.append(len(pcm) / 2 / sr); continue
        a, sr = voz.sintetizar(t)
        if not pcm:
            pcm = b'\x00\x00' * int(0.15 * sr)
        t0.append(round(len(pcm) / 2 / sr, 3))
        pcm += a + b'\x00\x00' * int(0.45 * sr)
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp:
        w = wave.open(tmp.name, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(pcm); w.close()
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp.name, '-ac', '1', '-b:a', '48k',
                        destino], check=True)
    os.unlink(tmp.name)
    return t0, round(len(pcm) / 2 / sr, 2)


# --------------------------------------------------------------------------- principal
def audios_previos(d, voz):
    """{textos hablados: (mp3, tiempos, duracion)} de una salida anterior."""
    s = open(os.path.join(d, 'datos.js'), encoding='utf8').read()
    x = json.loads(s[s.index('{'):s.rstrip().rindex(';')])
    v = next((v for v in x['voces'] if v['id'] == voz), None)
    if not v:
        return {}
    return {tuple(([b['encabezado_voz']] if b.get('encabezado_voz') else ['']) + [p['voz'] for p in b['partes']]):
            (os.path.join(d, 'audio', voz, b['id'] + '.mp3'), v['tiempos'][b['id']], v['duracion'][b['id']])
            for b in x['bloques']}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tex', required=True); ap.add_argument('--cap', type=int, required=True)
    ap.add_argument('--titulo', default='')
    ap.add_argument('--aux', required=True); ap.add_argument('--bib', required=True)
    ap.add_argument('--figs', default='.'); ap.add_argument('--voces', default='',
                                                    help='carpeta con voces Piper (cada una en su subcarpeta)')
    ap.add_argument('--voz', action='append', default=[], help="'piper:RUTA.onnx' o 'kokoro:CARPETA:ef_dora' (repetible)")
    ap.add_argument('--out', required=True); ap.add_argument('--sin-audio', action='store_true')
    ap.add_argument('--reusar', help='salida anterior de este capitulo: copia el audio de los parrafos cuyo texto hablado no cambio')
    ap.add_argument('--prefijo', default='', help="prefijo de los ids de bloque, p. ej. 'C3' (para combinar capitulos)")
    a = ap.parse_args()
    lab, bib = leer_aux(a.aux), leer_bib(a.bib)
    bloques = bloques_capitulo(re.sub(r'\\(?:enlargethispage|needspace)\{[^{}]*\}[ \t]*\n?', '', open(a.tex, encoding='utf8').read()), a.cap, lab)
    os.makedirs(os.path.join(a.out, 'img'), exist_ok=True)
    import datetime
    macros = {}
    mt = os.path.join(a.figs, 'main.tex')
    if os.path.exists(mt):
        for mm in re.finditer(r'^\\newcommand\{(\\\w+)\}\{(.*)\}\s*(?:%.*)?$', open(mt, encoding='utf8').read(), re.M):
            macros[mm.group(1)] = mm.group(2)
    datos = {'capitulo': a.cap, 'titulo': a.titulo, 'macros': macros, 'version': datetime.datetime.now().strftime('%Y%m%d%H%M'),
             'voces': [], 'bloques': []}
    sec_prev = None
    for n, b in enumerate(bloques, 1):
        b['id'] = a.prefijo + 'P%02d' % n
        b['cap'] = a.cap
        b['partes'] = partes_de(b, lab, bib)
        enc = []
        lugar = b['subsec'] or b['sec']
        if lugar != sec_prev:
            if b['sec'] and (sec_prev is None or not sec_prev.startswith(b['sec'].split(' ')[0])) and b['subsec']:
                enc.append(b['sec'])
            if lugar:
                enc.append(lugar)
            sec_prev = lugar
        b['encabezado_voz'] = ' '.join('Sección ' + e.split(' ', 1)[0].replace('.', ' punto ') + '. ' + e.split(' ', 1)[1] + '.' for e in enc)
        if b['tipo'] == 'figura':
            base = os.path.splitext(os.path.basename(b['img']))[0]
            src = os.path.join(a.figs, b['img'])
            if src.endswith('.pdf'):
                # pdftocairo y no pdftoppm, que ajusta las lineas a pixeles enteros y les cambia el grosor
                subprocess.run(['pdftocairo', '-png', '-r', '260', '-singlefile', src,
                                os.path.join(a.out, 'img', base)], check=True)
            else:
                shutil.copy(src, os.path.join(a.out, 'img', base + '.png'))
            b['img'] = 'img/%s.png' % base
            b['partes'][0]['voz'] = 'Figura %s. ' % b['num'].replace('.', ' punto ') + b['partes'][0]['voz']
        if b['tipo'] == 'tabla':
            rot = b.get('rotulo', 'Tabla')
            base = ('algoritmo_' if rot == 'Algoritmo' else 'tabla_') + (b['num'] or b['id']).replace('.', '_')
            imagen_tabla(b['tabular'], os.path.join(a.figs, 'main.tex'), os.path.join(a.out, 'img', base), bib, lab)
            b['img'] = 'img/%s.png' % base
            b['partes'][0]['voz'] = rot + ' %s. ' % b['num'].replace('.', ' punto ') + b['partes'][0]['voz']
        if b['tipo'] == 'destacado' and b['partes']:
            b['partes'][0]['voz'] = b['titulo'] + ' ' + b['partes'][0]['voz']
        if b['tipo'] == 'item' and b['partes'] and b['etiqueta'] != '•':
            et = b['etiqueta']
            if et.startswith('OE'):
                et = 'Objetivo específico ' + et[2:]
            elif et.startswith('('):
                et = 'Punto ' + {'(i)': 'uno', '(ii)': 'dos', '(iii)': 'tres', '(iv)': 'cuatro'}.get(et, et)
            b['partes'][0]['voz'] = et.rstrip('.') + '. ' + b['partes'][0]['voz']
        datos['bloques'].append({k: b[k] for k in ('id', 'cap', 'tipo', 'sec', 'subsec', 'partes', 'encabezado_voz')
                                 if k in b} | {k: b[k] for k in ('titulo', 'etiqueta', 'img', 'num', 'rotulo') if k in b} |
                                {'tex': b['tex']})
    if not a.sin_audio:
        specs = list(a.voz) + (['piper:' + d for d in sorted(glob.glob(os.path.join(a.voces, '*', '*.onnx')))]
                               if a.voces else [])
        for spec in specs:
            voz = cargar_voz(spec)
            nombre = voz.id
            os.makedirs(os.path.join(a.out, 'audio', nombre), exist_ok=True)
            tiempos, durs = {}, {}
            previos = audios_previos(a.reusar, nombre) if a.reusar else {}
            for b in datos['bloques']:
                textos = ([b['encabezado_voz']] if b['encabezado_voz'] else ['']) + [p['voz'] for p in b['partes']]
                if tuple(textos) in previos:
                    mp3, tiempos[b['id']], durs[b['id']] = previos[tuple(textos)]
                    shutil.copy(mp3, os.path.join(a.out, 'audio', nombre, b['id'] + '.mp3'))
                    continue
                t0, dur = audio_bloque(voz, textos, os.path.join(a.out, 'audio', nombre, b['id'] + '.mp3'))
                tiempos[b['id']] = t0[1:]; durs[b['id']] = dur
                print(nombre, b['id'], dur, 's', flush=True)
            datos['voces'].append({'id': nombre, 'tiempos': tiempos, 'duracion': durs})
    for b in datos['bloques']:
        for p in b['partes']:
            p.pop('voz_dbg', None)
    with open(os.path.join(a.out, 'datos.js'), 'w', encoding='utf8') as f:
        f.write('window.LECTOR = ' + json.dumps(datos, ensure_ascii=False, indent=1) + ';\n')
    print('bloques:', len(datos['bloques']))


if __name__ == '__main__':
    main()
