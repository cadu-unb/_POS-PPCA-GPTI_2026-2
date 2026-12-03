#!/usr/bin/env bash
# Gera a versao de ENVIO em envio/ (dentro de TEX/). Sem grifo azul e sem marcas de revisao:
# \revisaofalse + \revtextotrue. Nao altera os .tex, MD/ nem out/ (a versao de trabalho fica intacta).
# Nao apaga nada: so sobrescreve os arquivos de envio/.
#
# Saida em TEX/envio/: 6 PDFs, 6 .tex limpos, figuras/ e MD/ (6 Markdown).
# Uso:  bash envio.sh
# Se o Markdown mudou, regenere antes os .tex:  python3 ferramentas/gerar_tex.py
cd "$(dirname "$0")" || exit 1
P=$(basename "$(cd ../.. && pwd)")
DOCS="${P}_Reciclagem1_Relatorio_PT ${P}_Reciclagem1_Report_EN ${P}_Reciclagem1_Poster_PT ${P}_Reciclagem1_Poster_EN ${P}_Reciclagem1_Licoes_PT ${P}_Reciclagem1_Lessons_EN"

mkdir -p envio/MD
cp -r figuras envio/
for d in $DOCS; do
  [ -f "$d.tex" ] || { echo "falta $d.tex"; exit 1; }
  # versao limpa (grifo desligado, texto novo incluido) + remove o bloco de comentarios das chaves de revisao.
  # [\\] casa uma barra invertida literal (evita problemas de escape).
  sed -e 's/^[\\]revisaotrue.*$/\\revisaofalse/' \
      -e 's/^[\\]revtextofalse.*$/\\revtextotrue/' \
      -e 's/^[\\]revtextotrue.*$/\\revtextotrue/' \
      -e '/^% =* CHAVES DE REVISAO/,/^% Versao para entrega/d' \
      "$d.tex" > "envio/$d.tex"
  # confere que a versao limpa foi mesmo aplicada; senao aborta
  { grep -q '^[\\]revisaofalse' "envio/$d.tex" \
    && grep -q '^[\\]revtextotrue' "envio/$d.tex" \
    && ! grep -q '^[\\]revisaotrue' "envio/$d.tex"; } \
    || { echo "ERRO: chaves de revisao nao foram trocadas em envio/$d.tex"; exit 1; }
  cp "../MD/$d.md" envio/MD/ || exit 1
done

cd envio || exit 1
for d in $DOCS; do
  echo ">> $d (duas passagens)"
  for i in 1 2; do
    pdflatex -interaction=nonstopmode -halt-on-error "$d.tex" > /dev/null \
      || { echo "ERRO em $d (veja envio/$d.log)"; exit 1; }
  done
done
rm -f *.aux *.log *.out *.toc *.lof *.lot *.ps
echo "pronto: $(pwd)"
ls *.pdf
