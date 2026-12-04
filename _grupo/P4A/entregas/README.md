# P4A — entregas (Markdown e LaTeX)

Seis arquivos exigidos, em `MD/`: relatório, pôster e lições, em português e inglês.

| Produto | PT | EN |
| --- | --- | --- |
| Relatório técnico-científico | `MD/P4A_Reciclagem1_Relatorio_PT.md` | `MD/P4A_Reciclagem1_Report_EN.md` |
| Pôster (1 página) | `MD/P4A_Reciclagem1_Poster_PT.md` | `MD/P4A_Reciclagem1_Poster_EN.md` |
| Lições aprendidas (1–2 páginas) | `MD/P4A_Reciclagem1_Licoes_PT.md` | `MD/P4A_Reciclagem1_Lessons_EN.md` |

**Estado:** conteúdo escrito em `MD/` e versão LaTeX em `TEX/` (estilo `style2` da P3D: relatório A4 em Times com capa da UnB; pôster `a0poster` A1 retrato em duas colunas). Os seis `.tex` **compilam sem erro** (pdflatex, WSL) e os PDFs estão em `TEX/out/`: relatório com 29 (PT) e 29 (EN) páginas, pôster e lições com 1 página cada. A versão EN foi traduzida com apoio de IA e **não foi revisada** por humano.

**Pendências:** (1) a P3C (25/11/2026) já está aplicada (PV01–PV08 na ordem consolidada, complementos S+, I+ e A+, fluxos F04, quatro passos de adaptação, relatório final no formato do PMBOK 6, item 4.7.3.3); falta validar com os representantes dos domínios SIPA e acompanhar as doze pendências da P3C (§3.3); (2) revisão cruzada pelos quatro integrantes; (3) conferir nomes de processos, contagens, referências e equivalência PT/EN; (4) conferir autoria se a entrega for de colégio SRS; (5) conferir visualmente os PDFs (figuras em TikZ redesenhadas a partir dos esboços Mermaid; tabelas com larguras automáticas).

## LaTeX (`TEX/`)

- `ferramentas/gerar_tex.py` gera os seis `.tex` a partir de `MD/` (a entrega vem do nome da pasta). **Regenerar sobrescreve os `.tex`**: edite o Markdown, não o `.tex`.
- `compilar.sh` compila (duas passagens cada): `bash compilar.sh` (tudo), `relatorio`, `poster` ou `licoes`. Requer `pdflatex` com `a0poster`, `tikz`, `adjustbox`, `titlesec`, `tocloft`, `fancyhdr`, `longtable`.
- Ajustes do pôster (tamanho do texto, divisão das colunas) em `POSTER_FONT` e `POSTER_SPLIT`, no topo do gerador.
- Siglas do relatório: dicionário `SIGLAS` no gerador (só expansões sustentadas pelo texto).
- **Marcação de revisão.** O gerador compara `MD/` com `MD/anterior/`: trechos anteriores à revisão atual continuam em **azul**. Compara também as chamadas de revisão do `.tex` atual com as do commit base `b6cfcbac` (fixado em `REV_BASE_COMMIT`): trechos da rodada seguinte ficam em **laranja**; trechos alterados na última revisão (em relação ao commit `81dd4b5`, fixado em `REV_GREEN_COMMIT`) ficam em **verde** (`#92ff8a`), só nos arquivos de revisão (`TEX/out/`), nunca em `TEX/envio/`. As chaves `\revisaotrue/\revisaofalse` ligam e desligam os grifos na versão de trabalho; `\revtextotrue/\revtextofalse` alternam o texto novo e o anterior, com a limitação de que seções, tabelas e figuras removidas não voltam. Para a versão limpa, use `bash envio.sh`, que gera `.tex` diretamente dos Markdown sem comandos de revisão.

```
cd /mnt/c/Users/Cadu/Documents/GitHub/_POS-PPCA-GPTI_2026-2/_grupo/P4A/entregas/TEX
bash compilar.sh              # os 6 documentos
bash compilar.sh limpar       # apaga auxiliares de out/
```

## Versão de envio (`TEX/envio/`)

Gera a versão final para enviar, sem grifos nem macros de revisão, diretamente de `MD/`. **Não altera** `MD/`, os `.tex` da raiz nem `TEX/out/`; atualiza os arquivos de `TEX/envio/` (6 PDFs, 6 `.tex` limpos, `figuras/` e `MD/` com os 6 Markdown).

```
cd /mnt/c/Users/Cadu/Documents/GitHub/_POS-PPCA-GPTI_2026-2/_grupo/P4A/entregas/TEX
bash envio.sh                 # gera/atualiza envio/ (versão de envio)
```
