# P4B — entregas (Markdown e LaTeX)

Seis arquivos exigidos, em `MD/`: relatório, pôster e lições, em português e inglês.

| Produto | PT | EN |
| --- | --- | --- |
| Relatório técnico-científico | `MD/P4B_Reciclagem1_Relatorio_PT.md` | `MD/P4B_Reciclagem1_Report_EN.md` |
| Pôster (1 página) | `MD/P4B_Reciclagem1_Poster_PT.md` | `MD/P4B_Reciclagem1_Poster_EN.md` |
| Lições aprendidas (1–2 páginas) | `MD/P4B_Reciclagem1_Licoes_PT.md` | `MD/P4B_Reciclagem1_Lessons_EN.md` |

**Projeto delimitado:** implantação da configuração DSQ1 (registro e visibilidade) do gêmeo digital do R3 em cooperativa-piloto hipotética (CH-1).

**Estado:** conteúdo escrito em `MD/` e versão LaTeX em `TEX/` (estilo `style2` da P3D: relatório A4 em Times com capa da UnB; pôster `a0poster` A1 retrato em duas colunas). Os seis `.tex` **compilam sem erro** (pdflatex, WSL) e os PDFs estão em `TEX/out/`: relatório com 22 (PT) e 22 (EN) páginas, pôster e lições com 1 página cada. A versão EN foi traduzida com apoio de IA e **não foi revisada** por humano.

**Pendências:** confirmar cooperativa/patrocinador real, cotações, linha de base; comparar o guia P4A com a P3C; revisão cruzada; conferência de números, referências e PT/EN; autoria.

## LaTeX (`TEX/`)

- `ferramentas/gerar_tex.py` gera os seis `.tex` a partir de `MD/` (a entrega vem do nome da pasta). **Regenerar sobrescreve os `.tex`**: edite o Markdown, não o `.tex`.
- `compilar.sh` compila (duas passagens cada): `bash compilar.sh` (tudo), `relatorio`, `poster` ou `licoes`. Requer `pdflatex` com `a0poster`, `tikz`, `adjustbox`, `titlesec`, `tocloft`, `fancyhdr`, `longtable`.
- Ajustes do pôster (tamanho do texto, divisão das colunas) em `POSTER_FONT` e `POSTER_SPLIT`, no topo do gerador.
- Siglas do relatório: dicionário `SIGLAS` no gerador (só expansões sustentadas pelo texto).

```
cd /mnt/c/Users/Cadu/Documents/GitHub/_POS-PPCA-GPTI_2026-2/_grupo/P4B/entregas/TEX
bash compilar.sh              # os 6 documentos
bash compilar.sh relatorio    # só relatórios PT e EN
bash compilar.sh poster       # só pôsteres
bash compilar.sh licoes       # só lições
bash compilar.sh limpar       # apaga auxiliares de out/
```