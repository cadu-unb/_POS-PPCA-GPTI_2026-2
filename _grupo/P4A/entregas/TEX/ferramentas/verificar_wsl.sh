cd "$1" || exit 1
P=$(basename "$(cd ../.. && pwd)")
for d in ${P}_Reciclagem1_Relatorio_PT ${P}_Reciclagem1_Report_EN ${P}_Reciclagem1_Poster_PT ${P}_Reciclagem1_Poster_EN ${P}_Reciclagem1_Licoes_PT ${P}_Reciclagem1_Lessons_EN; do
  for i in 1 2; do pdflatex -output-directory=out -interaction=nonstopmode $d.tex > out/$d.txt 2>&1; done
  echo "== $d: $(grep -c '^!' out/$d.txt) erros; $(grep -o 'Output written.*' out/$d.txt)"
  grep -A3 '^!' out/$d.txt | head -12
done
