# Grupo — GPTI 2026-2 (PPCA/UnB)

Entregas do nosso grupo na disciplina **Gestão de Projetos de TI (GPTI)**, PPCA/CIC/UnB. Cada pasta `P…` é uma atividade.

## Integrantes

Nas atividades **de grupo** (por exemplo, P3A e P3D), a autoria é sempre destas quatro pessoas:

| Nome | Matrícula |
| --- | --- |
| Filipe Alves de Sousa | 261108383 |
| Emanuel Brandão de Galvão Correia | 262114213 |
| Ruben Isaac Dias da Silva | 262115391 |
| Carlos Eduardo da Silva Papa | 261107680 |

Nas atividades **de colégio** (grupo de grupos, como o professor definiu), podem entrar mais pessoas além destas quatro. Nesses casos, listar os integrantes de cada grupo na entrega correspondente.

> Origem das matrículas: capa do relatório da P2A (`P2A/mainV2.tex`). Conferir se algo mudou antes de cada envio.

## Identificação do grupo

| Item | Valor |
| --- | --- |
| Grupo SIPA | Privacidade 2 |
| Componente do Sistema de Resíduos Sólidos | Reciclagem 1 (`SRSR3.SIPA-CC` / `DSRSR3.SIPA-CC`) |
| Código usado nos pôsteres | 3p2 / 3R31 |
| Professores | Dr. João Mello da Silva e Dr. Edison Ishikawa |

## Pastas

| Pasta | Conteúdo |
| --- | --- |
| `P2A/` | Descrição do gêmeo digital de Reciclagem (relatório e pôster) |
| `P2B/` | Consolidação dos três segmentos (Mobilizador Digital, Reciclagem, Aterro) |
| `P3A/` | Privacidade como domínio de desempenho proposto para o PMBOK 8 |
| `P3D/` | Síntese do PMBOK 8: princípios, áreas de foco, domínios e adaptação sob medida |
| `P4A/` | Guia de gestão sob medida para o gêmeo digital do componente Reciclagem 1, a partir da P3C |
| `P4B/` | Marcos iniciais do projeto R3: pré-projeto, termo de abertura e plano de gestão |

Em `P3A/` e `P3D/`: `enunciado.md`, `plano-abordagem.md`, `plano-melhorias.md` e `entregas/` (`MD/` com o conteúdo e `TEX/` com o LaTeX; ver `entregas/TEX/README.md`).

## Onde os nomes aparecem no código

Se a lista de integrantes mudar, atualizar nestes pontos (em `P3A` e `P3D`):

- `entregas/TEX/ferramentas/gerar_tex.py`: dicionário `MEMBERS` (relatórios e lições).
- `entregas/TEX/ferramentas/gerar_style2.py`: lista `AUTORES` (nomes e matrículas na capa `style2`) e `prof_v` (professores).
- Pôsteres (`*_Poster_*.tex` e `*_Poster_*_style2.tex`): bloco de autores e de professores.
- `entregas/MD/*`: linhas "Integrantes" e "Professores" dos relatórios e das lições.
