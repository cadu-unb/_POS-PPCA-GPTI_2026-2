#!/usr/bin/env bash
# Compila os seis documentos da entrega (rodar de dentro de TEX/). Cada um passa duas vezes (sumário e listas).
# Uso: bash compilar.sh          (todos)
#      bash compilar.sh relatorio|poster|licoes   (só um tipo, PT e EN)
#      bash compilar.sh limpar   (apaga os auxiliares de out/)
cd "$(dirname "$0")" || exit 1
mkdir -p out
P=$(basename "$(cd ../.. && pwd)")
compila() {
  for d in "$@"; do
    echo ">> $d (duas passagens)"
    for i in 1 2; do
      pdflatex -output-directory=out -interaction=nonstopmode -halt-on-error "$d.tex" > /dev/null || { echo "ERRO em $d (veja out/$d.log)"; exit 1; }
    done
  done
}
limpar() { rm -f out/*.aux out/*.log out/*.out out/*.toc out/*.lof out/*.lot; }
case "${1:-tudo}" in
  relatorio) compila ${P}_Reciclagem1_Relatorio_PT ${P}_Reciclagem1_Report_EN ;;
  poster)    compila ${P}_Reciclagem1_Poster_PT ${P}_Reciclagem1_Poster_EN ;;
  licoes)    compila ${P}_Reciclagem1_Licoes_PT ${P}_Reciclagem1_Lessons_EN ;;
  limpar)    limpar; exit 0 ;;
  *)         compila ${P}_Reciclagem1_Relatorio_PT ${P}_Reciclagem1_Report_EN \
                     ${P}_Reciclagem1_Poster_PT ${P}_Reciclagem1_Poster_EN \
                     ${P}_Reciclagem1_Licoes_PT ${P}_Reciclagem1_Lessons_EN ;;
esac
limpar
