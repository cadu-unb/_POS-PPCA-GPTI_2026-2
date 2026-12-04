#!/usr/bin/env bash
# Gera a versao de ENVIO em envio/ (dentro de TEX/), sem macros nem grifos de revisao.
# Nao altera os .tex, MD/ nem out/ da versao de trabalho.
# Nao apaga nada: so sobrescreve os arquivos de envio/.
#
# Saida em TEX/envio/: 6 PDFs, 6 .tex limpos, figuras/ e MD/ (6 Markdown).
# Uso:  bash envio.sh
# O gerador le diretamente os Markdown e grava os .tex limpos em envio/.
cd "$(dirname "$0")" || exit 1
P=$(basename "$(cd ../.. && pwd)")
DOCS="${P}_Reciclagem1_Relatorio_PT ${P}_Reciclagem1_Report_EN ${P}_Reciclagem1_Poster_PT ${P}_Reciclagem1_Poster_EN ${P}_Reciclagem1_Licoes_PT ${P}_Reciclagem1_Lessons_EN"

mkdir -p envio/MD
cp -r figuras envio/
REV_OFF=1 TEX_OUTPUT_DIR="$PWD/envio" python3 ferramentas/gerar_tex.py || exit 1
for d in $DOCS; do
  [ -f "envio/$d.tex" ] || { echo "falta envio/$d.tex"; exit 1; }
  ! grep -Eq '[\\]rev(n|natual|texto|isao|bloco|del|row|it|note)' "envio/$d.tex" \
    || { echo "ERRO: marca de revisao em envio/$d.tex"; exit 1; }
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
