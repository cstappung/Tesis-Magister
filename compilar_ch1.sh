#!/bin/sh
# Compila main_ch1.tex (paginas preliminares y Capitulo 1).
set -e
if [ ! -f main.aux ]; then
  pdflatex -interaction=nonstopmode main >/dev/null
  bibtex main >/dev/null
  pdflatex -interaction=nonstopmode main >/dev/null
fi
# Solo las etiquetas de los capitulos 2 a 8 y de los anexos
grep -E '^\\newlabel\{(ch[2-8]|(sec|subsec|fig|tab|eq|alg):ch[2-8]_|apA|apB)[^}]*\}' main.aux > main_ext.aux
pdflatex -interaction=nonstopmode main_ch1 >/dev/null
bibtex main_ch1 >/dev/null
pdflatex -interaction=nonstopmode main_ch1 >/dev/null
pdflatex -interaction=nonstopmode main_ch1
