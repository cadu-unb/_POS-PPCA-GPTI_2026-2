"""Gera os .tex (estilo "style2" da P3D) a partir dos Markdown congelados em ../MD.

Uso (de qualquer pasta):
    python ferramentas/gerar_tex.py

Lê ../MD/<ENTREGA>_Reciclagem1_{Relatorio_PT,Report_EN,Poster_PT,Poster_EN,Licoes_PT,Lessons_EN}.md
e escreve os seis .tex na pasta TEX (relatório e lições: article A4, Times, títulos azuis;
pôster: a0poster A1 retrato, duas colunas). Não compila nada (ver compilar.sh).
O mesmo script serve a P4A e a P4B: a entrega vem do nome da pasta.
As figuras (Mermaid no Markdown) são redesenhadas em TikZ a partir dos rótulos dos nós.
Regenerar SOBRESCREVE os .tex: edite o Markdown, não o .tex.
"""

from __future__ import annotations

import difflib
from collections import Counter
import math
import os
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

TEX = Path(__file__).resolve().parent.parent
ENTREGA = TEX.parent                # .../P4A/entregas
PROJ = ENTREGA.parent.name          # P4A | P4B
MD = ENTREGA / "MD"

# --- Marcação de revisão (o que mudou em relação à versão anterior) ----------------------------
# A versão anterior fica em ../MD/anterior/ (mesmos nomes de arquivo). O script compara cada Markdown
# com o seu par e marca no .tex o que é novo ou foi reformulado, com as mesmas chaves do artigo STE
# (\revisaotrue/\revisaofalse e \revtextotrue/\revtextofalse, no início de cada .tex).
# Para trocar a versão de comparação: substitua os arquivos de MD/anterior/. Sem a pasta, não marca nada.
# Valores iniciais das chaves nos .tex gerados (podem ser trocados no próprio .tex, sem regerar):
REV_GRIFO = os.environ.get("REV_GRIFO", "1") != "0"    # 1 = trechos novos/alterados com fundo azul
REV_TEXTO = os.environ.get("REV_TEXTO", "1") != "0"    # 1 = texto novo incluído; 0 = volta ao texto anterior
REV = os.environ.get("REV_OFF", "0") != "1" and (MD / "anterior").is_dir()
TEX_OUTPUT = Path(os.environ.get("TEX_OUTPUT_DIR", TEX))
REV_BASE_COMMIT = "b6cfcbac7e8b73a717ca3055e7acea8acbb2e834"  # antes da rodada laranja
REV_GREEN_COMMIT = "81dd4b5bdbcc27683e4ceada1f638215b5af0ed4"  # antes da última rodada (verde, #92ff8a)

AUTORES = [
    ("Filipe Alves de Sousa", "261108383"),
    ("Emanuel Brandão de Galvão Correia", "262114213"),
    ("Ruben Isaac Dias da Silva", "262115391"),
    ("Carlos Eduardo da Silva Papa", "261107680"),
]

POSTER_FONT = {"P4A": (21, 26), "P4B": (21, 26)}   # corpo/entrelinha do pôster (ajustar para caber em uma página)

POSTER_SPLIT = {"P4A": 5, "P4B": 5}   # nº de blocos (incl. a ideia central) na coluna esquerda; vazio = automático

KINDS = {  # tipo -> (arquivo MD, idioma)
    "Relatorio_PT": "pt", "Report_EN": "en",
    "Poster_PT": "pt", "Poster_EN": "en",
    "Licoes_PT": "pt", "Lessons_EN": "en",
}

L = {
    "pt": {
        "babel": "english,brazil", "autores": "Autores", "grupo": "Grupo Reciclagem 1 e Privacidade 2",
        "disc": "Disciplina", "disc_v": "Gestão de Projetos de TI (GPTI) -- PPCA/CIC/UnB",
        "prof": "Professores", "prof_v": "Dr. João Mello da Silva e Dr. Edison Ishikawa",
        "entrega": "Entrega", "cidade": "Brasília -- DF, 2026", "sumario": "Sumário",
        "figs": "Lista de ilustrações", "tabs": "Lista de tabelas",
        "siglas": "Lista de abreviaturas e siglas", "refs": "Referências",
        "hl": f"GPTI/PPCA/UnB • Entrega {PROJ} • Grupo SIPA Privacidade 2",
        "natureza": "Nota de natureza", "codigo": "Código", "tab": "Tabela", "fig": "Figura",
        "caps": "brazil",
        "rev": "Versão com grifo de revisão: azul = novo ou reformulado em relação à versão anterior (pasta MD/anterior); laranja = revisão seguinte; verde = última revisão.",
        "figalt": "(figura alterada nesta versão)",
    },
    "en": {
        "babel": "brazil,english", "autores": "Authors", "grupo": "Recycling 1 and Privacy 2 Groups",
        "disc": "Course", "disc_v": "IT Project Management (GPTI) -- PPCA/CIC/UnB",
        "prof": "Professors", "prof_v": "Dr. João Mello da Silva and Dr. Edison Ishikawa",
        "entrega": "Deliverable", "cidade": "Brasília -- DF, 2026", "sumario": "Contents",
        "figs": "List of figures", "tabs": "List of tables",
        "siglas": "List of abbreviations and acronyms", "refs": "References",
        "hl": f"GPTI/PPCA/UnB • Deliverable {PROJ} • SIPA Privacy 2 Group",
        "natureza": "Nature of the document", "codigo": "Code", "tab": "Table", "fig": "Figure",
        "caps": "english",
        "rev": "Revision-highlight version: blue = new or reworded relative to the previous version (folder MD/anterior); orange = following revision; green = latest revision.",
        "figalt": "(figure changed in this version)",
    },
}
HEADER_RIGHT = {
    "P4A": {"pt": "Guia R3 : relatório final", "en": "R3 guide : final report"},
    "P4B": {"pt": "Marcos R3 : relatório final", "en": "R3 milestones : final report"},
}

# ---------------------------------------------------------------------------
# Siglas (só expansões que o próprio texto sustenta)
# ---------------------------------------------------------------------------
SIGLAS = {
    "P4A": {
        "pt": [
            ("A1–A4", "Agentes de IA do gêmeo digital (recomendam; a decisão é humana)"),
            ("AEDR", "Portfólio de saneamento básico: água, esgoto, drenagem e resíduos"),
            ("ANPD", "Autoridade Nacional de Proteção de Dados"),
            ("C1, T1, T2, C2", "Grupos funcionais do R3: coleta seletiva, triagem, transformação e comercialização"),
            ("CH-1", "Cooperativa hipotética (fictícia) usada no cenário demonstrativo"),
            ("D", "Aterro (sistema vizinho do R3); em D1–D10, decisões de gestão do guia"),
            ("DM", "Mobilizador Digital (sistema vizinho do R3)"),
            ("DSQ1, DSQ2, DSQ3, DSQn", "Configurações de referência do gêmeo digital, em cadeia"),
            ("FSPC", "Função, estrutura, processo e contexto"),
            ("G1, G2, G3", "Portões (gates) de decisão do guia: vale iniciar; pode coletar dados; avançar de DSQ"),
            ("GPH.SIPA", "Consolidação do guia de gestão de projetos com a lente SIPA (P3C)"),
            ("GPTI", "Gestão de Projetos de TI"),
            ("IA", "Inteligência artificial"),
            ("IN, PL, EX, MC, CL", "Áreas de foco do PMBOK 8: Iniciação, Planejamento, Execução, Monitoramento e controle, Encerramento"),
            ("LGPD", "Lei Geral de Proteção de Dados Pessoais (Lei 13.709/2018)"),
            ("NIST", "National Institute of Standards and Technology"),
            ("P3A, P3B, P3C", "Entregas anteriores da disciplina: proposta de domínio (P3A), consolidação por domínio (P3B) e consolidação GPH.SIPA (P3C)"),
            ("PV01–PV08", "Processos do domínio Privacidade (P+) consolidados na P3C"),
            ("SU01–SU07, I01–I04, A01–A04", "Processos candidatos de Sustentabilidade, Inovação e Análise de Negócios da P3C"),
            ("H4E", "Arquitetura provisória de Análise de Negócios da P3C (A01–A04)"),
            ("P3RD", "Programa de prevenção, redução, mobilizador digital, reúso, reciclagem e descarte"),
            ("PMBOK", "Project Management Body of Knowledge"),
            ("PMI", "Project Management Institute"),
            ("PISO", "Procura, Industrialização, Solução e Oferta; lente de leitura do valor"),
            ("PNRS", "Política Nacional de Resíduos Sólidos"),
            ("R3", "Reciclagem 1: componente de reciclagem de resíduos secos por cooperativas de catadores"),
            ("RIPD", "Relatório de Impacto à Proteção de Dados Pessoais"),
            ("SIPA", "Sustentabilidade, Inovação, Privacidade e Análise de negócios com decisões ajustadas a riscos"),
            ("SLU", "Serviço de Limpeza Urbana"),
            ("SRS", "Sistema de resíduos sólidos"),
        ],
        "en": [
            ("A1–A4", "Digital twin AI agents (they recommend; the decision is human)"),
            ("AEDR", "Basic sanitation portfolio: water, sewage, drainage and waste"),
            ("ANPD", "Brazilian National Data Protection Authority"),
            ("C1, T1, T2, C2", "R3 functional groups: selective collection, sorting, transformation and commercialisation"),
            ("CH-1", "Hypothetical (fictitious) cooperative used in the demonstration scenario"),
            ("D", "Landfill (neighbouring system of R3); in D1–D10, management decisions of the guide"),
            ("DM", "Digital Mobiliser (neighbouring system of R3)"),
            ("DSQ1, DSQ2, DSQ3, DSQn", "Reference configurations of the digital twin, in a chain"),
            ("FSPC", "Function, structure, process and context"),
            ("G1, G2, G3", "Decision gates of the guide: worth starting; may collect data; advance from a DSQ"),
            ("GPH.SIPA", "Consolidation of the project management guide with the SIPA lens (P3C)"),
            ("GPTI", "IT Project Management (course)"),
            ("AI", "Artificial intelligence"),
            ("IN, PL, EX, MC, CL", "PMBOK 8 Focus Areas: Initiating, Planning, Executing, Monitoring and Controlling, Closing"),
            ("LGPD", "Brazilian General Personal Data Protection Law (Law 13,709/2018)"),
            ("NIST", "National Institute of Standards and Technology"),
            ("P3A, P3B, P3C", "Earlier course deliverables: domain proposal (P3A), per-domain consolidation (P3B) and GPH.SIPA consolidation (P3C)"),
            ("PV01–PV08", "Processes of the Privacy domain (P+) consolidated in P3C"),
            ("SU01–SU07, I01–I04, A01–A04", "Candidate processes of Sustainability, Innovation and Business Analysis in P3C"),
            ("H4E", "Provisional Business Analysis architecture of P3C (A01–A04)"),
            ("P3RD", "Programme of prevention, reduction, digital mobiliser, reuse, recycling and disposal"),
            ("PMBOK", "Project Management Body of Knowledge"),
            ("PMI", "Project Management Institute"),
            ("PISO", "Demand, Industrialization, Solution and Offer (Procura, Industrialização, Solução, Oferta)"),
            ("PNRS", "Brazilian National Solid Waste Policy"),
            ("R3", "Recycling 1: recycling of dry waste by cooperatives of waste pickers"),
            ("DPIA/RIPD", "Data protection impact assessment (RIPD in Brazil)"),
            ("SIPA", "Sustainability, Innovation, Privacy and Business analysis with risk-adjusted decisions"),
            ("SLU", "Urban Cleaning Service"),
            ("SWM", "Solid waste management system (SRS)"),
            ("ICT", "Information and communication technology"),
        ],
    },
    "P4B": {
        "pt": [
            ("A0–A4", "Alternativas comparadas no business case"),
            ("B1–B6", "Benefícios pretendidos"),
            ("C1–C6", "Condições para decidir se vale iniciar (portão G1)"),
            ("C1, T1, T2, C2", "Grupos funcionais do R3: coleta seletiva, triagem, transformação e comercialização"),
            ("CH-1", "Cooperativa hipotética (fictícia) usada como piloto"),
            ("DSQ1, DSQ2, DSQ3", "Configurações de referência do gêmeo digital, em cadeia; este projeto trata da DSQ1"),
            ("G1, G2, G3", "Portões de decisão: vale iniciar; pode coletar dados; avançar ou repetir"),
            ("GPTI", "Gestão de Projetos de TI"),
            ("H1–H8", "Hipóteses de delimitação do projeto"),
            ("IA", "Inteligência artificial"),
            ("LGPD", "Lei Geral de Proteção de Dados Pessoais (Lei 13.709/2018)"),
            ("N1–N5", "Necessidades identificadas (Marco 1)"),
            ("PMBOK", "Project Management Body of Knowledge"),
            ("PMI", "Project Management Institute"),
            ("PV01–PV08", "Processos do domínio Privacidade (P+) consolidados na P3C"),
            ("R3", "Reciclagem 1: componente de reciclagem de resíduos secos por cooperativas de catadores"),
            ("RIPD", "Relatório de Impacto à Proteção de Dados Pessoais"),
            ("RS1–RS10", "Riscos do registro inicial de riscos do projeto"),
            ("SIPA", "Sustentabilidade, Inovação, Privacidade e Análise de negócios com decisões ajustadas a riscos"),
            ("SRS", "Sistema de resíduos sólidos"),
        ],
        "en": [
            ("A0–A4", "Alternatives compared in the business case"),
            ("B1–B6", "Intended benefits"),
            ("C1–C6", "Conditions to decide whether it is worth starting (gate G1)"),
            ("C1, T1, T2, C2", "R3 functional groups: selective collection, sorting, transformation and commercialisation"),
            ("CH-1", "Hypothetical (fictitious) cooperative used as the pilot"),
            ("DSQ1, DSQ2, DSQ3", "Reference configurations of the digital twin, in a chain; this project addresses DSQ1"),
            ("G1, G2, G3", "Decision gates: worth starting; may collect data; advance or repeat"),
            ("GPTI", "IT Project Management (course)"),
            ("H1–H8", "Project delimitation hypotheses"),
            ("AI", "Artificial intelligence"),
            ("LGPD", "Brazilian General Personal Data Protection Law (Law 13,709/2018)"),
            ("N1–N5", "Identified needs (Milestone 1)"),
            ("PMBOK", "Project Management Body of Knowledge"),
            ("PMI", "Project Management Institute"),
            ("PV01–PV08", "Processes of the Privacy domain (P+) consolidated in P3C"),
            ("R3", "Recycling 1: recycling of dry waste by cooperatives of waste pickers"),
            ("DPIA/RIPD", "Data protection impact assessment (RIPD in Brazil)"),
            ("RS1–RS10", "Risks of the initial project risk register"),
            ("SIPA", "Sustainability, Innovation, Privacy and Business analysis with risk-adjusted decisions"),
            ("SWM", "Solid waste management system (SRS)"),
            ("ICT", "Information and communication technology"),
        ],
    },
}

# ---------------------------------------------------------------------------
# Inline Markdown -> LaTeX
# ---------------------------------------------------------------------------
SYM = {"→": r"\sRarr{}", "≥": r"\sGeq{}", "≤": r"\sLeq{}",   # macros sem argumento (o soul do grifo não aceita \ensuremath)
       "×": r"\sTimes{}", "Ą": r"\k{A}", "ą": r"\k{a}"}
SYM_DEFS = (r"\newcommand{\sRarr}{\ensuremath{\rightarrow}}\newcommand{\sGeq}{\ensuremath{\geq}}"
            r"\newcommand{\sLeq}{\ensuremath{\leq}}\newcommand{\sTimes}{\ensuremath{\times}}")
SPECIAL = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
           "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}


def esc(s: str) -> str:
    out = []
    for ch in s:
        out.append(SPECIAL.get(ch) or SYM.get(ch) or ch)
    return "".join(out)


TOKEN = re.compile(r"(\*\*.+?\*\*|(?<![\w*])\*(?=\S)[^*]+?(?<=\S)\*(?![\w*])|`[^`]+`|https?://[^\s)\]]+)")


def _inline(s: str) -> str:
    s = re.sub(r'"([^"\n]+)"', "“\\1”", s)   # aspas retas -> tipográficas (babel brazil usa " como atalho)
    s = s.replace("<br/>", "\x00")
    out, pos = [], 0
    for m in TOKEN.finditer(s):
        out.append(esc(s[pos:m.start()]))
        t = m.group(0)
        if t.startswith("**"):
            out.append(r"\textbf{" + _inline(t[2:-2]) + "}")
        elif t.startswith("`"):
            out.append(r"\texttt{" + esc(t[1:-1]) + "}")
        elif t.startswith("http"):
            url = t.rstrip(".,;")
            tail = t[len(url):]
            out.append(r"\url{" + url + "}" + esc(tail))
        else:
            out.append(r"\textit{" + _inline(t[1:-1]) + "}")
        pos = m.end()
    out.append(esc(s[pos:]))
    return "".join(out).replace("\x00", r"\\ ")


def plain(s: str) -> str:
    """Texto sem marcação (para medir tamanhos e para títulos de sumário)."""
    s = re.sub(r"\*\*|\*|`", "", s)
    return s.replace("<br/>", " ")


# ---------------------------------------------------------------------------
# Revisão: comparação com MD/anterior e marcação do que mudou
# ---------------------------------------------------------------------------
class Marked(str):
    """Texto novo (igual ao Markdown atual) que carrega a comparação com a versão anterior.

    segs  : lista de (tipo, novo, antigo); tipo "eq" (igual) ou "chg" (novo/alterado; antigo "" se só entrou)
    parts : comparações de partes (legenda, título sem número, referência)
    """
    segs = None
    parts = None
    isnew = False
    isdel = False

    def __new__(cls, s, segs=None, parts=None, isnew=False, isdel=False):
        o = super().__new__(cls, s)
        o.segs, o.parts, o.isnew, o.isdel = segs, parts, isnew, isdel
        return o


class Row(list):
    st = None          # None | "new" | "del"


NEWB, DELB, CHGCODE = set(), set(), set()   # id() dos blocos novos, removidos (restaurados) e figuras alteradas


def st_of(b):
    return "new" if id(b) in NEWB else "del" if id(b) in DELB else None


def norm(s):
    return " ".join(str(s).split())


def strip_num(t):
    return re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", t)


def balanced(t):
    return (t.count("**") % 2 == 0 and t.count("`") % 2 == 0 and t.count('"') % 2 == 0
            and t.replace("**", "").count("*") % 2 == 0)


def sentences(s):
    """Frases sem cortar marcações (negrito, itálico, código, aspas)."""
    out, cur = [], ""
    for p in re.split(r"(?<=[.!?;:])\s+", norm(s)):
        cur = (cur + " " + p) if cur else p
        if balanced(cur):
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out


def diff_segments(new, old):
    """None se igual; senão lista de segmentos (eq/chg) por frase."""
    if norm(new) == norm(old):
        return None
    a, b = sentences(old), sentences(new)
    segs = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            segs += [("eq", s, s) for s in b[j1:j2]]
        else:
            segs.append(("chg", " ".join(b[j1:j2]), " ".join(a[i1:i2])))
    return segs


def mk_chg(new, old, **kw):
    segs = diff_segments(new, old)
    return Marked(new, segs, **kw) if segs else new


def mk_new(new, **kw):
    return Marked(new, [("chg", new, "")], isnew=True, **kw) if str(new).strip() else new


def part(txt, name, value):
    """Parte de um texto marcado (legenda, título, referência) com a sua própria comparação."""
    if not isinstance(txt, Marked):
        return value
    if txt.isnew:
        return mk_new(value)
    if txt.isdel:
        return Marked(value, [("chg", "", value)], isdel=True)
    segs = (txt.parts or {}).get(name)
    return Marked(value, segs) if segs else value


def _hl_pieces(n):
    """Novo texto -> \\revn{..} por trecho (URL e quebras de linha ficam fora do grifo)."""
    res = []
    for piece in re.split(r"(<br/>|\x01)", n):
        if piece in ("<br/>", "\x01"):
            res.append(r"\\ " if piece == "<br/>" else piece)
            continue
        for q in re.split(r"(\\url\{[^}]*\})", _inline(piece)):
            if q.startswith(r"\url{"):
                res.append(r"\revnu{%s}" % q)
            elif q.strip():
                res.append(r"\revn{%s}" % q)
    return "".join(res)


def inline(s) -> str:
    if REV and isinstance(s, Marked) and s.segs:
        out = []
        for k, n, o in s.segs:
            if k == "eq":
                out.append(_inline(n))
            else:
                out.append(_hl_pieces(n) + (r"\revo{%s}" % _inline(o) if o else ""))
        return " ".join(out)
    return _inline(str(s))


def revwrap(chunk, st):
    """Bloco inteiro novo (some em \\revtextofalse) ou removido (só aparece em \\revtextofalse)."""
    if not REV or not st:
        return chunk
    env = "revblocoX" if st == "new" else "revdelX"
    return "\\begin{%s}\n%s\n\\end{%s}" % (env, chunk, env)


def pad(r, ncol):
    nr = Row(list(r) + [""] * (ncol - len(r)))
    nr.st = getattr(r, "st", None)
    return nr


def row_tex(r, sep):
    cells = " & ".join(inline(c) for c in r) + sep
    st = getattr(r, "st", None)
    if REV and st == "new":
        return r"\revrow{%s}" % cells
    if REV and st == "del":
        return r"\revrowold{%s}" % cells
    return cells


def item_tex(it, pre=""):
    if REV and isinstance(it, Marked) and it.isdel:
        return r"\revitold{\item %s}" % _inline(str(it))
    if REV and isinstance(it, Marked) and it.isnew:
        return r"\revit{\item %s}" % inline(it)
    return r"\item " + inline(it)


REV_PRE = r"""
% ============================ CHAVES DE REVISAO ==============================
% Trocar APENAS as duas linhas abaixo (\revisaotrue <-> \revisaofalse; \revtextotrue <-> \revtextofalse).
% O que e "novo" ou "alterado" vem da comparacao com MD/anterior (feita por ferramentas/gerar_tex.py).
%  1) GRIFO:  \revisaotrue  -> trechos novos ou reformulados saem com fundo azul
%             \revisaofalse -> os mesmos trechos, sem grifo (versao limpa)
%  2) TEXTO:  \revtextotrue  -> o texto novo faz parte do documento
%             \revtextofalse -> volta ao texto anterior: trechos novos SAEM e os reformulados
%                               mostram a redacao antiga (tabelas, secoes e figuras novas saem;
%                               secoes, tabelas e figuras removidas nao voltam)
% Versao para entrega: \revisaofalse + \revtextotrue.
\newif\ifrevisao
\newif\ifrevtexto
@GRIFO@
@TEXTO@
\usepackage{soul}
\usepackage{comment}
\definecolor{revcor}{RGB}{204,235,243}
\definecolor{revlaranja}{RGB}{255,220,170}
\definecolor{revverde}{HTML}{92FF8A}
\sethlcolor{revcor}
@SYMDEFS@
\newcommand{\revn}[1]{\ifrevtexto\ifrevisao\hl{#1}\else#1\fi\fi}   % trecho novo (grifado)
\newcommand{\revnatual}[1]{\ifrevtexto\ifrevisao\sethlcolor{revlaranja}\hl{#1}\sethlcolor{revcor}\else#1\fi\fi} % revisao atual
\newcommand{\revnverde}[1]{\ifrevtexto\ifrevisao\sethlcolor{revverde}\hl{#1}\sethlcolor{revcor}\else#1\fi\fi} % última revisão
\newcommand{\revnu}[1]{\ifrevtexto#1\fi}                          % URL dentro de trecho novo (sem grifo)
\newcommand{\revo}[1]{\ifrevtexto\else#1\fi}                      % redacao anterior
\newcommand{\revrow}[1]{\ifrevtexto#1\fi}
\newcommand{\revrowold}[1]{\ifrevtexto\else#1\fi}
\newcommand{\revit}[1]{\ifrevtexto#1\fi}
\newcommand{\revitold}[1]{\ifrevtexto\else#1\fi}
\newcommand{\revnote}[1]{\ifrevtexto\ifrevisao\par{\footnotesize\hl{#1}}\par\fi\fi}
\ifrevtexto
  \newenvironment{revblocoX}{}{}
  \excludecomment{revdelX}
\else
  \excludecomment{revblocoX}
  \newenvironment{revdelX}{}{}
\fi
"""


def rev_pre():
    if not REV:
        return SYM_DEFS
    return (REV_PRE.replace("@GRIFO@", r"\revisao" + ("true" if REV_GRIFO else "false") + r"    % <-- GRIFO")
            .replace("@TEXTO@", r"\revtexto" + ("true" if REV_TEXTO else "false") + r"    % <-- TEXTO")
            .replace("@SYMDEFS@", SYM_DEFS))


def align(old, new, key, text, kind, thr=0.4):
    """Alinha duas listas. Devolve operações na ordem do novo:
    ("same", o, n), ("chg", o, n), ("new", n), ("del", o)."""
    sm = difflib.SequenceMatcher(None, [key(x) for x in old], [key(x) for x in new], autojunk=False)
    ops = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            ops += [("same", old[i1 + d], new[j1 + d]) for d in range(i2 - i1)]
        elif tag == "delete":
            ops += [("del", o) for o in old[i1:i2]]
        elif tag == "insert":
            ops += [("new", n) for n in new[j1:j2]]
        else:
            pos = i1
            for n in new[j1:j2]:
                best, br = None, 0.0
                wn = text(n).split()
                for i in range(pos, i2):
                    o = old[i]
                    if kind(o) != kind(n):
                        continue
                    r = difflib.SequenceMatcher(None, text(o).split(), wn, autojunk=False).ratio()
                    if r > br:
                        best, br = i, r
                if best is not None and br >= thr:
                    ops += [("del", o) for o in old[pos:best]]
                    ops.append(("chg", old[best], n))
                    pos = best + 1
                else:
                    ops.append(("new", n))
            ops += [("del", o) for o in old[pos:i2]]
    return ops


def bkey(b):
    k = b[0]
    if k == "p":
        return ("p", norm(b[1]))
    if k == "h":
        return ("h", b[1], norm(b[2]))
    if k == "table":
        return ("t", tuple(tuple(norm(c) for c in r) for r in b[1]))
    if k == "list":
        return ("l", b[1], tuple(norm(x) for x in b[2]))
    if k == "quote":
        return ("q", tuple(norm(x) for x in b[1]))
    if k == "code":
        return ("c", b[2].strip())
    return (k, b[1] if len(b) > 1 else "")


def btext(b):
    k = b[0]
    if k == "p":
        return str(b[1])
    if k == "h":
        return strip_num(b[2])
    if k == "table":
        return " | ".join(c for r in b[1] for c in r)
    if k == "list":
        return " ".join(b[2])
    if k == "quote":
        return " ".join(b[1])
    if k == "code":
        return b[2]
    return ""


def _parts_p(new, old):
    """Comparação de partes de um parágrafo: legenda (título e resto) e referência."""
    parts = {}
    mn, mo = CAP.match(new), CAP.match(old)
    if mn and mo:
        for nm, gi, rs in (("cap_t", 3, True), ("cap_r", 4, False)):
            a, b = mn.group(gi), mo.group(gi)
            if rs:
                a, b = a.rstrip("."), b.rstrip(".")
            sg = diff_segments(a, b)
            if sg:
                parts[nm] = sg
    rn, ro = re.match(r"^\[(\d+)\]\s+(.*)$", new), re.match(r"^\[(\d+)\]\s+(.*)$", old)
    if rn and ro:
        sg = diff_segments(rn.group(2), ro.group(2))
        if sg:
            parts["ref"] = sg
    return parts


def _new_block(b):
    k = b[0]
    if k == "p":
        nb = ("p", mk_new(b[1]))
    elif k == "h":
        nb = ("h", b[1], mk_new(b[2]))
    elif k == "table":
        rows = []
        for r in b[1]:
            rr = Row(mk_new(c) for c in r)
            rr.st = "new"
            rows.append(rr)
        nb = ("table", rows)
    elif k == "list":
        nb = ("list", b[1], [mk_new(x) for x in b[2]])
    elif k == "quote":
        nb = ("quote", [mk_new(x) for x in b[1]])
    else:
        nb = b
    if k != "aviso":
        NEWB.add(id(nb))
    return nb


def _chg_block(o, n):
    k = n[0]
    if k == "p":
        m = mk_chg(n[1], o[1], parts=_parts_p(n[1], o[1]))
        return ("p", m)
    if k == "h":
        sg = diff_segments(strip_num(n[2]), strip_num(o[2]))
        return ("h", n[1], Marked(n[2], None, {"title": sg}) if sg else n[2])
    if k == "list":
        ops = align(o[2], n[2], norm, str, lambda x: 0)
        items = []
        for op in ops:
            if op[0] == "same":
                items.append(op[2])
            elif op[0] == "chg":
                items.append(mk_chg(op[2], op[1]))
            elif op[0] == "new":
                items.append(mk_new(op[1]))
            else:
                items.append(Marked(op[1], [("chg", "", op[1])], isdel=True))
        return ("list", n[1], items)
    if k == "table":
        hd = Row(mk_chg(c, o[1][0][j]) if j < len(o[1][0]) else mk_new(c) for j, c in enumerate(n[1][0]))
        rows = [hd]
        ops = align(o[1][1:], n[1][1:], lambda r: tuple(norm(c) for c in r), lambda r: " ".join(r), lambda r: 0)
        for op in ops:
            if op[0] == "same":
                rows.append(op[2])
            elif op[0] == "chg":
                rr = Row(mk_chg(c, op[1][j]) if j < len(op[1]) and norm(c) != norm(op[1][j]) else c
                         for j, c in enumerate(op[2]))
                rows.append(rr)
            elif op[0] == "new":
                rr = Row(mk_new(c) for c in op[1])
                rr.st = "new"
                rows.append(rr)
            else:
                rr = Row(op[1])
                rr.st = "del"
                rows.append(rr)
        return ("table", rows)
    if k == "quote":
        if len(o[1]) == len(n[1]):
            return ("quote", [mk_chg(a, b) for a, b in zip(n[1], o[1])])
        return ("quote", [mk_new(a) for a in n[1]])
    if k == "code":
        nb = n
        CHGCODE.add(id(nb))
        return nb
    return n


def annotate(old_blocks, new_blocks, restore_del=True):
    """Marca em new_blocks o que é novo/alterado em relação a old_blocks; parágrafos removidos voltam
    como blocos "removidos" (só aparecem em \\revtextofalse)."""
    out = []
    for op in align(old_blocks, new_blocks, bkey, btext, lambda b: b[0]):
        if op[0] == "same":
            out.append(op[2])
        elif op[0] == "new":
            out.append(_new_block(op[1]))
        elif op[0] == "chg":
            out.append(_chg_block(op[1], op[2]))
        elif restore_del and op[1][0] == "p" and not CAP.match(op[1][1]):
            nb = ("p", Marked(op[1][1], [("chg", "", op[1][1])], isdel=True))
            DELB.add(id(nb))
            out.append(nb)
    return out


def load_blocks(fname):
    """Markdown atual -> blocos, já comparados com MD/anterior/<mesmo nome> quando existir."""
    NEWB.clear(); DELB.clear(); CHGCODE.clear()      # ids de blocos de outro documento não valem aqui
    blocks = parse((MD / fname).read_text(encoding="utf-8"))
    old = MD / "anterior" / fname
    if REV and old.exists():
        blocks = annotate(parse(old.read_text(encoding="utf-8")), blocks)
    return blocks


# ---------------------------------------------------------------------------
# Análise do Markdown em blocos
# ---------------------------------------------------------------------------
def parse(md: str):
    lines = md.splitlines()
    blocks, i, n = [], 0, len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.lstrip().startswith("<!--"):
            j, txt = i, ln
            while "-->" not in lines[j]:
                j += 1
                txt += " " + lines[j]
            if "AVISO-IA:INICIO" in txt:
                blocks.append(("aviso", "ini"))
            elif "AVISO-IA:FIM" in txt:
                blocks.append(("aviso", "fim"))
            i = j + 1
            continue
        if ln.startswith("```"):
            lang, j, body = ln[3:].strip(), i + 1, []
            while not lines[j].startswith("```"):
                body.append(lines[j])
                j += 1
            blocks.append(("code", lang, "\n".join(body)))
            i = j + 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m:
            blocks.append(("h", len(m.group(1)), m.group(2).strip()))
            i += 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < n and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            rows = [r for r in rows if not all(re.fullmatch(r":?-+:?", c) for c in r)]
            blocks.append(("table", rows))
            continue
        if ln.startswith(">"):
            paras = []
            while i < n and lines[i].startswith(">"):
                t = lines[i][1:].strip()
                if t:
                    paras.append(t)
                i += 1
            blocks.append(("quote", paras))
            continue
        m = re.match(r"^(\d+)\.\s+(.*)$", ln)
        if m or re.match(r"^[-*]\s+", ln):
            ordered = bool(m)
            items = []
            while i < n and lines[i].strip() and (re.match(r"^(\d+\.|[-*])\s+", lines[i]) or lines[i].startswith("  ")):
                mm = re.match(r"^(\d+\.|[-*])\s+(.*)$", lines[i])
                if mm:
                    items.append(mm.group(2))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            blocks.append(("list", ordered, items))
            continue
        para = []
        while i < n and lines[i].strip() and not re.match(r"^(#{1,4}\s|\||```|>|<!--)", lines[i]) \
                and not re.match(r"^(\d+\.|-)\s", lines[i]):
            para.append(lines[i])
            i += 1
        text = ""
        for k, p in enumerate(para):
            hard = p.endswith("  ") and k < len(para) - 1
            text += p.strip() + (r" \\ " if hard else " ")
        blocks.append(("p", text.strip().replace(r" \\ ", "\x01")))
    return blocks


CAP = re.compile(r"^\*\*(Tabela|Table|Figura|Figure)\s+(\w+)\s+—\s+(.*?)\*\*\s*(.*)$")

# ---------------------------------------------------------------------------
# Tabelas
# ---------------------------------------------------------------------------


def col_fractions(rows):
    ncol = max(len(r) for r in rows)
    ws = []
    for j in range(ncol):
        cells = [plain(r[j]) for r in rows if j < len(r)]
        lens = [len(c) for c in cells]
        mean = sum(lens) / len(lens)
        mx = max(lens)
        w = max(7.0, (0.65 * mean + 0.35 * min(mx, 3 * mean)) ** 0.85)
        ws.append(w)
    tot = sum(ws)
    fr = [w / tot for w in ws]
    # largura mínima: a maior palavra da coluna (em ~92 caracteres de linha) cabe sem estourar
    cap = 92.0
    mins = []
    for j in range(ncol):
        lw = max((len(w) for r in rows if j < len(r) for w in plain(r[j]).split()), default=3)
        mins.append((min(lw, 14) + 2.5) / cap)
    for _ in range(4):
        low = [j for j in range(ncol) if fr[j] < mins[j]]
        if not low:
            break
        fixed = sum(mins[j] for j in low)
        free = [j for j in range(ncol) if j not in low]
        ftot = sum(fr[j] for j in free)
        for j in low:
            fr[j] = mins[j]
        for j in free:
            fr[j] = fr[j] / ftot * (1 - fixed)
    tot = sum(fr)
    return [f / tot for f in fr]


def table_tex(rows, caption=None, label=None, small="small", counter=None):
    ncol = max(len(r) for r in rows)
    rows = [pad(r, ncol) for r in rows]
    fr = col_fractions(rows)
    spec = "@{}" + "".join(
        r">{\raggedright\arraybackslash}p{\dimexpr(\linewidth-%d\tabcolsep)*%d/1000\relax}" % (2 * ncol, round(f * 1000))
        for f in fr) + "@{}"
    head = " & ".join(r"\textbf{" + inline(c) + "}" if not c.startswith("**") else inline(c) for c in rows[0]) + r"\\"
    body = "\n".join(row_tex(r, r"\\[3pt]") for r in rows[1:])
    cap = ""
    if caption:
        short = re.sub(r"\s+", " ", plain(caption))
        cap = r"\caption[{" + esc(short) + "}]{" + inline(caption) + r"}" + (r"\label{" + label + "}" if label else "") + r"\\" + "\n"
    out = [r"\begingroup" + (r"\renewcommand{\thetable}{%s}" % counter[1] if counter and counter[1] else "")
           + r"\SingleSpacing\%s" % small]
    if counter:
        out.append(r"\setcounter{table}{%d}" % (counter[0] - 1))
    out.append(r"\begin{longtable}{%s}" % spec)
    out.append(cap + r"\toprule" + "\n" + head + "\n" + r"\midrule" + "\n" + r"\endfirsthead")
    out.append(r"\toprule" + "\n" + head + "\n" + r"\midrule" + "\n" + r"\endhead")
    out.append(r"\bottomrule" + "\n" + r"\endfoot" + "\n" + r"\bottomrule" + "\n" + r"\endlastfoot")
    out.append(body)
    out.append(r"\end{longtable}")
    out.append(r"\endgroup")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Figuras: Mermaid -> TikZ a partir dos rótulos dos nós
# ---------------------------------------------------------------------------
def mm_nodes(code: str):
    nodes = {}
    for m in re.finditer(r'(\w+)\s*(?:\[\[?|\(\(|\{\{|\[)"(.*?)"(?:\]\]?|\)\)|\}\}|\])', code):
        nodes[m.group(1)] = m.group(2)
    return nodes


def lab(s: str) -> str:
    return inline(s)


def fig_tikz(code: str, fs: str, up: bool = False):
    nodes = mm_nodes(code)
    solid = re.findall(r"-->\|([^|]+)\|", code)
    dashed = re.findall(r"-\.\s+(.+?)\s+\.->", code)
    pre = (r"\begin{adjustbox}{" + (r"width=\linewidth" if up else r"max width=\linewidth,center") + "}\n"
           r"\begin{tikzpicture}[font=\sffamily" + fs + r",")
    styles = (r"box/.style={draw=exLine,fill=bandaProativa,thick,rounded corners=2pt,align=center,minimum height=9mm,inner sep=4pt},"
              r"ext/.style={draw=exLine,fill=bandaValor,thick,rounded corners=2pt,align=center,minimum height=9mm,inner sep=4pt},"
              r"core/.style={draw=teal!70!black,fill=bandaResp,very thick,circle,align=center,inner sep=3pt},"
              r"gate/.style={draw=teal!70!black,fill=bandaResp,thick,diamond,aspect=1.6,inner sep=1pt,align=center,font=\sffamily\bfseries" + fs + r"},"
              r"mat/.style={-{Stealth[length=2.2mm]},thick,exLine},inf/.style={-{Stealth[length=2.2mm]},thick,dashed,teal!70!black}]")
    if "DM" in nodes and "C1" in nodes:  # fluxos do R3
        t = [pre + styles]
        t.append(r"\node[box](C1){%s};" % lab(nodes["C1"]))
        t.append(r"\node[box,right=7mm of C1](T1){%s};" % lab(nodes["T1"]))
        t.append(r"\node[box,right=7mm of T1](T2){%s};" % lab(nodes["T2"]))
        t.append(r"\node[box,right=7mm of T2](C2){%s};" % lab(nodes["C2"]))
        t.append(r"\begin{scope}[on background layer]\node[draw=exLine,rounded corners=4pt,fill=bandaResp!35,fit=(C1)(C2),"
                 r"inner sep=8pt,label={[font=\sffamily\bfseries" + fs + r"]above:%s}](R3){};\end{scope}" % lab(nodes["R3"]))
        t.append(r"\node[ext,left=30mm of R3.west,yshift=12mm](DM){%s};" % lab(nodes["DM"]))
        t.append(r"\node[ext,left=30mm of R3.west,yshift=-12mm](G){%s};" % lab(nodes["G"]))
        t.append(r"\node[ext,below=17mm of T1](D){%s};" % lab(nodes["D"]))
        t.append(r"\node[ext,below=17mm of T2](SLU){%s};" % lab(nodes["SLU"]))
        t.append(r"\node[ext,below=17mm of C2](B){%s};" % lab(nodes["B"]))
        t.append(r"\draw[mat](G.east) -- node[below,font=\sffamily\scriptsize,align=center]{%s} ([yshift=-5mm]R3.west);" % lab(solid[0]))
        t.append(r"\draw[inf](DM.east) -- node[below,font=\sffamily\scriptsize,align=center]{%s} ([yshift=5mm]R3.west);" % lab(dashed[0]))
        t.append(r"\draw[inf]([yshift=11mm]R3.west) -- node[above,font=\sffamily\scriptsize,align=center]{%s} ([yshift=3mm]DM.east);" % lab(dashed[1]))
        t.append(r"\draw[mat](T1.south) -- node[right,font=\sffamily\scriptsize]{%s} (D.north);" % lab(solid[1]))
        t.append(r"\draw[inf](T2.south) -- node[right,font=\sffamily\scriptsize]{%s} (SLU.north);" % lab(dashed[2]))
        t.append(r"\draw[inf](C2.south) -- node[right,font=\sffamily\scriptsize]{%s} (B.north);" % lab(dashed[3]))
        for a, b in (("C1", "T1"), ("T1", "T2"), ("T2", "C2")):
            t.append(r"\draw[mat](%s) -- (%s);" % (a, b))
        t.append(r"\end{tikzpicture}\end{adjustbox}")
        return "\n".join(t)
    if "G1" in nodes and "PL" in nodes:  # dez decisões e gates
        t = [pre + styles]
        order = ["IN", "G1", "PL", "G2", "EX", "MC", "G3", "CL"]
        for idx, k in enumerate(order):
            if idx == 0:
                pos = ""
            elif idx == 4:  # segunda linha em serpente: EX sob G2, fluxo para a esquerda
                pos = ",anchor=north,at={($(G2 |- PL.south)+(0,-17mm)$)}"
            elif idx > 4:
                pos = ",left=5mm of %s" % order[idx - 1]
            else:
                pos = ",right=5mm of %s" % order[idx - 1]
            if k.startswith("G"):
                code_, _, q = nodes[k].partition(" ")
                t.append(r"\node[gate%s](%s){%s};" % (pos, k, esc(code_)))
                t.append(r"\node[above=1mm of %s,font=\sffamily\scriptsize,text width=2.4cm,align=center]{%s};" % (k, lab(q)))
            else:
                t.append(r"\node[box,text width=3.3cm%s](%s){%s};" % (pos, k, lab(nodes[k])))
        for a_, b_ in zip(order, order[1:]):
            if a_ == "G2":
                t.append(r"\draw[mat](G2.south) -- (EX.north);")
            else:
                t.append(r"\draw[mat](%s) -- (%s);" % (a_, b_))
        if up:
            t.append(r"\draw[inf](MC.north) to[out=90,in=270,looseness=1.1] node[midway,left,font=\sffamily\scriptsize,fill=white,inner sep=1pt]{%s} (PL.south);" % lab(dashed[0]))
        else:
            t.append(r"\draw[inf](MC.north) -- ++(0,6mm) -| (PL.south);")
            t.append(r"\node[font=\sffamily\scriptsize,anchor=north east] at ($(PL.south)+(-1.5mm,-1mm)$){%s};" % lab(dashed[0]))
        t.append(r"\end{tikzpicture}\end{adjustbox}")
        return "\n".join(t)
    if "T" in nodes and "C" in nodes and "D" in nodes:  # características -> tailoring -> decisões
        t = [pre + styles]
        t.append(r"\node[ext,text width=5.4cm](C){%s};" % lab(nodes["C"]))
        t.append(r"\node[core,right=9mm of C](T){%s};" % lab(nodes["T"]))
        t.append(r"\node[box,text width=5.0cm,right=9mm of T](D){%s};" % lab(nodes["D"]))
        t.append(r"\draw[mat](C)--(T); \draw[mat](T)--(D);")
        t.append(r"\end{tikzpicture}\end{adjustbox}")
        return "\n".join(t)
    if "N" in nodes and "G" in nodes:  # cadeia dos cinco marcos
        t = [pre + styles]
        # No pôster A1, cinco cartões em uma linha reduzem demais as letras.
        # Duas linhas em serpente mantêm a ordem 1→5 e ocupam a largura disponível.
        for k, pos in (("N", ""), ("B", ",right=8mm of N"),
                       ("P", ",right=8mm of B"), ("T", ",below=12mm of P"),
                       ("G", ",left=8mm of T")):
            t.append(r"\node[box,text width=5.6cm%s](%s){%s};" % (pos, k, lab(nodes[k])))
        for a, b in (("N", "B"), ("B", "P"), ("T", "G")):
            t.append(r"\draw[mat](%s) -- (%s);" % (a, b))
        t.append(r"\draw[mat](P.south) -- (T.north);")
        t.append(r"\end{tikzpicture}\end{adjustbox}")
        return "\n".join(t)
    return r"\fbox{(figura)}"


# ---------------------------------------------------------------------------
# Relatório
# ---------------------------------------------------------------------------
def preamble_article(lang, extra=""):
    l = L[lang]
    return r"""\documentclass[11pt,a4paper]{article}

\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{mathptmx}
\usepackage[scaled=.92]{helvet}
\usepackage[%s]{babel}
\usepackage[a4paper,margin=2.2cm,top=2.4cm,bottom=2.2cm,headheight=14pt]{geometry}
\usepackage{amsmath}
\usepackage{graphicx}
\usepackage[table]{xcolor}
\usepackage{array,tabularx,longtable,booktabs}
\usepackage{url}
\usepackage[expansion=false]{microtype}
\usepackage{titlesec,fancyhdr,caption,tocloft}
\usepackage{tikz,adjustbox}
\usetikzlibrary{positioning,arrows.meta,shapes.geometric,fit,backgrounds,calc}
\usepackage[colorlinks=true,linkcolor=Link,citecolor=Link,urlcolor=Link]{hyperref}
\Urlmuskip=0mu plus 1mu\relax

\definecolor{DarkBlue}{rgb}{0.12,0.15,0.60}
\definecolor{DarkGreen}{rgb}{0.10,0.50,0.10}
\definecolor{Link}{rgb}{0.10,0.25,0.75}
\definecolor{exLine}{RGB}{23,54,93}
\definecolor{bandaProativa}{RGB}{220,233,247}
\definecolor{bandaResp}{RGB}{200,240,236}
\definecolor{bandaValor}{RGB}{238,242,245}

%s
\newcommand{\SingleSpacing}{}
\newcommand{\onelineskip}{\baselineskip}
\newcommand{\fontetab}[1]{\par\vspace{3pt}{\small\noindent #1\par}}
\newenvironment{resumo}[1][Resumo]{\section*{#1}\noindent\ignorespaces}{\bigskip}
\newcommand{\refentry}[2]{\par\noindent\hangindent=1.0cm\hangafter=1\makebox[1.0cm][l]{[#1]}#2\par}

\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt plus 1pt}
\setlength{\emergencystretch}{3em}
\setcounter{secnumdepth}{3}
\setcounter{tocdepth}{2}
\renewcommand{\arraystretch}{1.1}
\setlength{\LTpre}{6pt}
\setlength{\LTpost}{0pt}

\titleformat{\section}{\sffamily\Large\color{DarkBlue}}{\thesection}{0.8em}{}
\titleformat{\subsection}{\sffamily\large\color{DarkBlue}}{\thesubsection}{0.8em}{}
\titleformat{\subsubsection}{\sffamily\normalsize\color{DarkBlue}}{\thesubsubsection}{0.8em}{}
\titlespacing*{\section}{0pt}{16pt plus 2pt}{7pt}
\titlespacing*{\subsection}{0pt}{12pt plus 2pt}{5pt}
\titlespacing*{\subsubsection}{0pt}{9pt plus 2pt}{4pt}

\captionsetup{font=small,labelfont=bf,labelsep=colon}
\addto\captionsbrazil{\renewcommand{\contentsname}{Sumário}\renewcommand{\listfigurename}{Lista de ilustrações}\renewcommand{\listtablename}{Lista de tabelas}\renewcommand{\figurename}{Figura}\renewcommand{\tablename}{Tabela}}
\renewcommand{\cftsecfont}{\bfseries}
\renewcommand{\cftsecpagefont}{\bfseries}
\renewcommand{\cftsecleader}{\cftdotfill{\cftdotsep}}
\setlength{\cftbeforesecskip}{2pt}\setlength{\cftbeforesubsecskip}{0pt}\setlength{\cftbeforetabskip}{0pt}
\renewcommand{\cftsubsecfont}{\footnotesize}\renewcommand{\cftsubsecpagefont}{\footnotesize}\renewcommand{\cftfigfont}{\footnotesize}\renewcommand{\cftfigpagefont}{\footnotesize}
\renewcommand{\cftfigfont}{\small}\renewcommand{\cftfigpagefont}{\small}
\renewcommand{\cfttabfont}{\footnotesize}\renewcommand{\cfttabpagefont}{\footnotesize}
%s
""" % (l["babel"], rev_pre(), extra)


def build_report(lang):
    l = L[lang]
    blocks = load_blocks(f"{PROJ}_Reciclagem1_{'Relatorio_PT' if lang == 'pt' else 'Report_EN'}.md")
    title = plain(blocks[0][2]) if blocks[0][0] == "h" else ""
    title_tex = _inline(str(blocks[0][2]))
    # parágrafo de metadados completo (Grupo/Integrantes/Professores/Natureza) vira nota de natureza
    meta_idx = next(i for i, b in enumerate(blocks) if b[0] == "p" and id(b) not in DELB
                    and re.match(r"^\*\*(Grupo SIPA|SIPA)", b[1]))
    meta = blocks[meta_idx][1]

    t = []
    t.append(f"% =============================================================================\n"
             f"% {PROJ} -- relatório técnico-científico ({lang.upper()}), estilo style2 (como P3D/P2B)\n"
             f"% ARQUIVO GERADO por ferramentas/gerar_tex.py a partir de ../MD. Para mudar o conteúdo,\n"
             f"% edite o Markdown e gere de novo. Marca da UnB em figuras/marca_unb.png.\n"
             f"% =============================================================================")
    t.append(preamble_article(lang))
    t.append(r"\pagestyle{fancy}" "\n" r"\fancyhf{}" "\n"
             r"\fancyhead[L]{\sffamily\small %s}" % l["hl"].replace("•", r"\textbullet{}") + "\n"
             r"\fancyhead[R]{\sffamily\small %s}" % esc(HEADER_RIGHT[PROJ][lang]) + "\n"
             r"\fancyfoot[C]{\small\thepage}" "\n" r"\renewcommand{\headrulewidth}{0.4pt}" "\n")
    t.append(r"\begin{document}")
    # capa
    rows = "\n".join("    %s & %s & %s & %s\\\\" % (a, b, c, d) for (a, b), (c, d) in
                     [((AUTORES[0][0], AUTORES[0][1]), (AUTORES[1][1], AUTORES[1][0])),
                      ((AUTORES[2][0], AUTORES[2][1]), (AUTORES[3][1], AUTORES[3][0]))])
    t.append(r"""\thispagestyle{empty}
\begin{center}
\vspace*{0.5cm}
\includegraphics[width=0.5\textwidth]{figuras/marca_unb.png}

\vspace{1.8cm}
{\Large\color{DarkGreen}\textsc{%s}\par}
\vspace{1.2cm}

{\small
\textbf{%s -- %s}\\[3pt]
\begin{tabular}{@{}l@{\hspace{0.5cm}}r@{\hspace{1.5cm}}r@{\hspace{0.5cm}}l@{}}
%s
\end{tabular}\\[6pt]
\textbf{%s:} %s\\
\textbf{%s:} %s\\
\textbf{%s:} %s -- %s | \textbf{%s:} 3p2 / 3R31\\[6pt]
%s\par}
%s
\end{center}
\clearpage
\pagenumbering{roman}
\setcounter{page}{2}
""" % (title_tex, l["autores"], l["grupo"], rows, l["disc"], l["disc_v"], l["prof"], l["prof_v"],
       l["entrega"], PROJ, "Grupo SIPA Privacidade 2" if lang == "pt" else "SIPA Privacy 2 Group", l["codigo"], l["cidade"],
       (r"\ifrevtexto\ifrevisao\vspace{8pt}{\footnotesize\hl{%s}\par}\fi\fi" % l["rev"]) if REV else ""))
    # resumo / abstract
    i = meta_idx + 1
    ab_head = blocks[i]
    assert ab_head[0] == "h", ab_head
    ab_name = ab_head[2]
    i += 1
    ab_paras = []
    while blocks[i][0] == "p":
        ab_paras.append(blocks[i][1])
        i += 1
    kw = [p for p in ab_paras if p.startswith("**Palavras-chave") or p.startswith("**Keywords")]
    ab = [p for p in ab_paras if p not in kw]
    t.append(r"\begin{resumo}[%s]" % esc(ab_name))
    for p in ab:
        t.append(inline(p) + "\n")
    for p in kw:
        t.append(r"\vspace{\onelineskip}" "\n" r"\noindent" + inline(p))
    t.append(r"\end{resumo}")
    # siglas
    t.append(r"\begingroup" "\n" r"\section*{%s}" "\n" r"\small" % l["siglas"])
    t.append(r"\begin{longtable}{@{}>{\raggedright\arraybackslash}p{3.4cm}>{\raggedright\arraybackslash}p{\dimexpr\linewidth-3.4cm-2\tabcolsep\relax}@{}}")
    for a, b in SIGLAS[PROJ][lang]:
        t.append(r"\textbf{%s} & %s\\[2pt]" % (esc(a), esc(b)))
    t.append(r"\end{longtable}" "\n" r"\endgroup")
    t.append(r"\tableofcontents" "\n" r"\vspace{2pt}" "\n" r"\listoffigures" "\n" r"\vspace{2pt}" "\n" r"\listoftables" "\n"
             r"\clearpage" "\n" r"\pagenumbering{arabic}" "\n" r"\setcounter{table}{0}" "\n")
    t.append(r"\begin{flushleft}\small\noindent\textbf{%s.} %s\end{flushleft}" % (l["natureza"], inline(meta).replace("\x01", "\\\\ ")))
    t.append(r"\vspace{\onelineskip}")

    # corpo
    secs = [0, 0, 0]
    pending = None
    in_refs = False
    fig_count = 0
    while i < len(blocks):
        b = blocks[i]
        i += 1
        kind = b[0]
        if kind == "h":
            lv, txt = b[1], b[2]
            m = re.match(r"^(\d+(?:\.\d+)*)\.?\s+(.*)$", txt)
            if lv == 2 and re.match(r"^(Referências|References)$", plain(txt)):
                t.append(r"\section*{%s}" "\n" r"\addcontentsline{toc}{section}{%s}" % (inline(txt), esc(plain(txt))))
                in_refs = True
                continue
            cmd = {2: "section", 3: "subsection", 4: "subsubsection"}[lv]
            if m:
                nums = m.group(1).split(".")
                depth = len(nums)
                secs[depth - 1] = int(nums[-1])
                for d in range(depth, 3):
                    secs[d] = 0
                if depth != lv - 1:
                    print("AVISO: nível/numeração inconsistente em", txt)
                tm = part(txt, "title", m.group(2))
                if REV and isinstance(tm, Marked) and tm.segs:     # título grifado: versão curta para sumário e marcadores do PDF
                    t.append(revwrap("\\%s[%s]{\\texorpdfstring{%s}{%s}}" % (cmd, esc(plain(m.group(2))), inline(tm), esc(plain(m.group(2)))), st_of(b)))
                else:
                    t.append(revwrap("\\%s{%s}" % (cmd, inline(m.group(2))), st_of(b)))
            else:
                t.append(revwrap("\\%s*{%s}\n\\addcontentsline{toc}{%s}{%s}" % (cmd, _inline(str(txt)), cmd, esc(plain(txt))), st_of(b)))
            continue
        if kind == "aviso":
            t.append("% AVISO-IA:INICIO" if b[1] == "ini" else "% AVISO-IA:FIM")
            continue
        if kind == "p":
            txt = b[1]
            mc = CAP.match(txt)
            if mc:
                what, num, ctitle, rest = mc.groups()
                ctitle = ctitle.rstrip(".")
                nxt = next((x for x in blocks[i:] if x[0] != "aviso" and id(x) not in DELB), None)
                is_fig = what in ("Figura", "Figure")
                counter = None
                mnum = re.match(r"^(\d+)([a-z]?)$", num)
                if mnum:
                    counter = (int(mnum.group(1)), num if mnum.group(2) else "")
                cap_t, cap_r = part(txt, "cap_t", ctitle), part(txt, "cap_r", rest)
                cst = "new" if (st_of(b) == "new" or (nxt is not None and st_of(nxt) == "new")) else None
                if is_fig and nxt and nxt[0] == "code":
                    i = blocks.index(nxt, i) + 1
                    fig_count += 1
                    fig_note = (r"\revnote{%s}" % l["figalt"] + "\n") if (REV and id(nxt) in CHGCODE) else ""
                    t.append(revwrap(r"\begin{figure}[!htbp]" "\n" r"\centering" "\n" + fig_tikz(nxt[2], r"\footnotesize") + "\n"
                             + (r"\setcounter{figure}{%d}" % (counter[0] - 1) + "\n" if counter else "")
                             + r"\caption[{%s}]{%s}\label{fig:%d}" % (esc(plain(ctitle)), inline(cap_t), fig_count)
                             + ("\n" + r"\par{\small %s\par}" % inline(cap_r) if rest else "")
                             + "\n" + fig_note + r"\end{figure}", cst))
                    continue
                if nxt and nxt[0] == "table":
                    i = blocks.index(nxt, i) + 1
                    after = ""
                    before = ""
                    if rest:
                        if re.match(r"^\*(Fonte|Source)", rest):
                            after = r"\fontetab{%s}" % inline(cap_r)
                        else:
                            before = "\\noindent " + inline(cap_r) + "\n"
                    ncol = max(len(r) for r in nxt[1])
                    small = "footnotesize" if ncol >= 4 else "small"
                    t.append(revwrap(before + table_tex(nxt[1], cap_t, None, small, counter) + ("\n" + after if after else ""), cst))
                    continue
            mr = re.match(r"^\[(\d+)\]\s+(.*)$", txt) if in_refs else None
            if mr:
                t.append(revwrap(r"\refentry{%s}{%s}" % (mr.group(1), inline(part(txt, "ref", mr.group(2)))), st_of(b)))
                continue
            t.append(revwrap(inline(txt).replace("\x01", r"\\ ") + "\n", st_of(b)))
            continue
        if kind == "table":
            ncol = max(len(r) for r in b[1])
            small = "footnotesize" if ncol >= 4 else "small"
            t.append(revwrap(table_tex(b[1], None, None, small) + "\n" + r"\vspace{4pt}", st_of(b)))
            continue
        if kind == "list":
            env = "enumerate" if b[1] else "itemize"
            t.append(revwrap(r"\begin{%s}\setlength{\itemsep}{1pt}\setlength{\parskip}{0pt}" % env + "\n"
                             + "\n".join(item_tex(it) for it in b[2]) + "\n" + r"\end{%s}" % env, st_of(b)))
            continue
        if kind == "quote":
            inner = r"\par\smallskip ".join(inline(p) for p in b[1])
            t.append(revwrap(r"\noindent\fcolorbox{DarkBlue}{white}{\parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}{\small %s}}" "\n" r"\medskip" % inner, st_of(b)))
            continue
        if kind == "code":
            continue
    out = "\n".join(t)
    # referências: parágrafos "[n] ..." -> \refentry
    out = re.sub(r"^\[(\d+)\]\s+(.*)$", lambda m: r"\refentry{%s}{%s}" % (m.group(1), m.group(2)), out, flags=re.M)
    out += "\n\n\\end{document}\n"
    return out


# ---------------------------------------------------------------------------
# Lições aprendidas (1-2 páginas)
# ---------------------------------------------------------------------------
def build_lessons(lang):
    l = L[lang]
    blocks = load_blocks(f"{PROJ}_Reciclagem1_{'Licoes_PT' if lang == 'pt' else 'Lessons_EN'}.md")
    t = [f"% {PROJ} -- lições aprendidas ({lang.upper()}), estilo style2. GERADO por ferramentas/gerar_tex.py a partir de ../MD.",
         preamble_article(lang)]
    t.append(r"\geometry{margin=2.2cm,top=2.2cm,bottom=2.0cm}" "\n"
             r"\setlength{\parskip}{4pt plus 1pt}" "\n"
             r"\pagestyle{fancy}\fancyhf{}" "\n"
             r"\fancyhead[L]{\sffamily\small %s}" % l["hl"].replace("•", r"\textbullet{}") + "\n"
             r"\fancyfoot[C]{\small\thepage}\renewcommand{\headrulewidth}{0.4pt}" "\n"
             r"\begin{document}" "\n" r"\small" "\n" r"\linespread{1.02}\selectfont" "\n")
    for b in blocks:
        if b[0] == "h" and b[1] == 1:
            t.append(r"\begin{center}{\sffamily\Large\color{DarkGreen}\textsc{%s}}\end{center}" % _inline(str(b[2])))
        elif b[0] == "h":
            t.append(revwrap(r"\subsection*{%s}" % inline(b[2]), st_of(b)))
        elif b[0] == "p":
            t.append(revwrap(inline(b[1]).replace("\x01", r"\\ ") + "\n", st_of(b)))
        elif b[0] == "aviso":
            t.append("% AVISO-IA:INICIO" if b[1] == "ini" else "% AVISO-IA:FIM")
        elif b[0] == "list":
            env = "enumerate" if b[1] else "itemize"
            t.append(revwrap(r"\begin{%s}" % env + "\n" + "\n".join(item_tex(x) for x in b[2]) + "\n" + r"\end{%s}" % env, st_of(b)))
    t.append(r"\end{document}")
    return "\n".join(t) + "\n"


# ---------------------------------------------------------------------------
# Pôster (a0poster A1 retrato, duas colunas)
# ---------------------------------------------------------------------------
def ident_tex(s):
    return inline(s).replace(chr(1), chr(92) * 2 + chr(10) + "    ")


def est_height(b, cpl=34):
    k = b[0]
    if k == "h":
        return 3
    if k == "p":
        return math.ceil(len(plain(b[1])) / cpl) + 0.6
    if k == "list":
        return sum(math.ceil(len(plain(x)) / (cpl - 3)) for x in b[2]) + 0.4
    if k == "table":
        ncol = max(len(r) for r in b[1])
        fr = col_fractions(b[1])
        h = 0
        for r in b[1]:
            h += max(math.ceil(len(plain(c)) / max(4, cpl * fr[j] * 1.15)) for j, c in enumerate(r)) + 0.5
        return h + 1
    if k == "code":
        return 19 if "G1" in b[2] else 9
    return 0


def build_poster(lang):
    l = L[lang]
    blocks = load_blocks(f"{PROJ}_Reciclagem1_{'Poster_PT' if lang == 'pt' else 'Poster_EN'}.md")
    title = blocks[0]
    assert title[0] == "h"
    ib = next(k for k in range(1, len(blocks)) if id(blocks[k]) not in DELB)
    ident = blocks[ib][1]           # grupo + código + integrantes + professores (um parágrafo)
    autores = ""
    rest = blocks[ib + 1:]
    # separa a ideia central (primeiro parágrafo após metadados) e o aviso final de IA
    body, aviso, in_aviso = [], [], False
    for b in rest:
        if b[0] == "aviso":
            in_aviso = b[1] == "ini"
            continue
        (aviso if in_aviso else body).append(b)
    # agrupa em seções
    secs, cur = [], None
    for b in body:
        if b[0] == "h":
            cur = {"head": b, "items": []}
            secs.append(cur)
        else:
            if cur is None:
                cur = {"head": None, "items": []}
                secs.append(cur)
            cur["items"].append(b)
    def sec_height(s):
        return (3 if s["head"] else 0) + sum(est_height(b) for b in s["items"])
    hs = [sec_height(s) for s in secs]
    best, split = None, 1
    for k in range(1, len(secs)):
        m = max(sum(hs[:k]), sum(hs[k:]))
        if best is None or m < best:
            best, split = m, k
    split = POSTER_SPLIT.get(PROJ) or split
    cols = [secs[:split], secs[split:]]

    def render_sec(s):
        o = []
        if s["head"]:
            o.append(revwrap(r"\LHead{%s}" "\n" % inline(s["head"][2]), st_of(s["head"])))
        pend = None
        for b in s["items"]:
            if b[0] == "p":
                o.append(revwrap(inline(b[1]).replace("\x01", r"\\ ") + "\n", st_of(b)))
            elif b[0] == "table":
                o.append(revwrap(poster_table(b[1]), st_of(b)))
            elif b[0] == "code":
                o.append(revwrap(r"\begin{center}" + fig_tikz(b[2], r"\footnotesize", up=True) + r"\end{center}"
                                 + ((r"\revnote{%s}" % l["figalt"]) if (REV and id(b) in CHGCODE) else ""), st_of(b)))
            elif b[0] == "list":
                env = "enumerate" if b[1] else "itemize"
                o.append(revwrap(r"\begin{%s}\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}" % env + "\n" +
                                 "\n".join(item_tex(x) for x in b[2]) + r"\end{%s}" % env, st_of(b)))
            elif b[0] == "quote":
                o.append(revwrap(r"\par ".join(inline(p) for p in b[1]), st_of(b)))
        return "\n".join(o) + ("\n\\vspace{0.55cm}\n" if PROJ == "P4A" else "\n\\vspace{0.3cm}\n")

    def poster_table(rows):
        ncol = max(len(r) for r in rows)
        rows = [pad(r, ncol) for r in rows]
        fr = col_fractions(rows)
        spec = "".join(r">{\raggedright\arraybackslash}p{%.3f\linewidth}" % (f * 0.94) for f in fr)
        out = [r"{\small\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.25}\noindent"
               r"\begin{tabular}{%s}" % spec, r"\hline"]
        out.append(" & ".join(r"\textbf{%s}" % inline(c) for c in rows[0]) + r"\\ \hline")
        for r in rows[1:]:
            out.append(row_tex(r, r"\\"))
        out.append(r"\hline\end{tabular}\par}")
        return "\n".join(out)

    left = "".join(render_sec(s) for s in cols[0])
    right = "".join(render_sec(s) for s in cols[1])
    aviso_txt = " ".join(inline(b[1]) for b in aviso if b[0] == "p")

    tpl = r"""% =============================================================================
% @PROJ@ -- pôster (@LANG@), estilo style2 (a0poster A1 retrato, como o pôster da P2A/P3D)
% ARQUIVO GERADO por ferramentas/gerar_tex.py a partir de ../MD. Ajuste o tamanho do texto em \corpo.
% Marca da UnB: figuras/marca_unb.png.
% =============================================================================
\documentclass[a1,portrait]{a0poster}
\usepackage[@BABEL@]{babel}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[absolute]{textpos}
\usepackage{graphicx}
\usepackage{color}
\usepackage[table]{xcolor}
\usepackage{amsmath,amssymb}
\usepackage{booktabs}
\usepackage{url}
\usepackage{tikz,adjustbox}
\usetikzlibrary{positioning,arrows.meta,shapes.geometric,fit,backgrounds,calc}

\definecolor{DarkBlue}{rgb}{0.1,0.1,0.5}
\definecolor{DarkGreen}{rgb}{0.10,0.50,0.10}
\definecolor{exLine}{RGB}{23,54,93}
\definecolor{bandaProativa}{RGB}{220,233,247}
\definecolor{bandaResp}{RGB}{200,240,236}
\definecolor{bandaValor}{RGB}{238,242,245}
@REVPRE@

\newcommand{\corpo}{@CORPO@}
\def\LHead#1{\noindent{\LARGE\color{DarkBlue} #1}\smallskip}
\newcommand{\quiteHuge}{\fontsize{50}{62}\selectfont}
\def\Title#1{\begin{center}\noindent{\quiteHuge\color{DarkGreen}#1}\end{center}}
\newcommand{\SingleSpacing}{}

\TPGrid[40mm,40mm]{23}{12}

\parindent=0pt
\parskip=0.5\baselineskip

\begin{document}
\corpo

\begin{textblock}{23}(0,0)
\centering
\includegraphics[width=16cm]{figuras/marca_unb.png}
\end{textblock}

\begin{textblock}{23}(0,0.45)
\Title{\textsc{@TITLE@}}
\end{textblock}

\begin{textblock}{23}(0,1.25)
\begin{center}
  \parbox{0.9\textwidth}{
    \small
    \begin{center}
    @IDENT@
    \end{center}
  }
\end{center}
\end{textblock}

\begin{textblock}{11}(0,2.15)
@LEFT@
\end{textblock}

\begin{textblock}{11}(12,2.15)
@RIGHT@
\end{textblock}

% AVISO-IA:INICIO
\begin{textblock}{23}(0,11.85)
{\small\noindent @AVISO@\par}
\end{textblock}
% AVISO-IA:FIM

\end{document}
"""
    out = tpl
    sz, ld = ((21, 26) if PROJ == "P4B" and lang == "en"
              else (21, 26) if PROJ == "P4A" and lang == "pt"
              else (21, 26) if PROJ == "P4A" and lang == "en"
              else POSTER_FONT[PROJ])
    for k, v in (("@REVPRE@", rev_pre()), ("@CORPO@", r"\fontsize{%d}{%d}\selectfont" % (sz, ld)), ("@PROJ@", PROJ),("@LANG@", lang.upper()), ("@BABEL@", l["babel"]), ("@TITLE@", inline(title[2])),
                 ("@IDENT@", ident_tex(ident)), ("@LEFT@", left), ("@RIGHT@", right), ("@AVISO@", aviso_txt)):
        out = out.replace(k, v)
    return out


def revision_calls(src):
    """Extrai chamadas completas de \\revn, inclusive argumentos com chaves internas."""
    calls = []
    for m in re.finditer(r"\\revn\{", src):
        depth, i = 1, m.end()
        while i < len(src) and depth:
            if src[i] == "\\" and i + 1 < len(src) and src[i + 1] in "{}":
                i += 2
                continue
            if src[i] == "{":
                depth += 1
            elif src[i] == "}":
                depth -= 1
            i += 1
        if depth == 0:
            calls.append((m.start(), i, src[m.start():i]))
    return calls


def mark_current_revision(src, name):
    """Mantém azul onde a chamada já existia na base fixa; novas chamadas ficam laranja."""
    if not REV:
        return src
    repo = TEX.parents[3]
    rel = (TEX / name).relative_to(repo).as_posix()
    old = subprocess.run(["git", "-C", str(repo), "show", f"{REV_BASE_COMMIT}:{rel}"],
                         capture_output=True, encoding="utf-8", errors="replace")
    if old.returncode:
        return src
    remaining = Counter(call for _, _, call in revision_calls(old.stdout))
    head = subprocess.run(["git", "-C", str(repo), "show", f"{REV_GREEN_COMMIT}:{rel}"],
                          capture_output=True, encoding="utf-8", errors="replace")
    in_head = None
    if not head.returncode:
        in_head = Counter(call for _, _, call in revision_calls(head.stdout.replace(r"\revnatual{", r"\revn{")))
    chunks, last = [], 0
    for start, end, call in revision_calls(src):
        chunks.append(src[last:start])
        if in_head is not None and not in_head[call]:
            chunks.append(call.replace(r"\revn{", r"\revnverde{", 1))
            last = end
            continue
        if in_head is not None:
            in_head[call] -= 1
        if remaining[call]:
            chunks.append(call)
            remaining[call] -= 1
        else:
            chunks.append(call.replace(r"\revn{", r"\revnatual{", 1))
        last = end
    chunks.append(src[last:])
    return "".join(chunks)


def main():
    TEX_OUTPUT.mkdir(parents=True, exist_ok=True)
    for kind, lang in KINDS.items():
        name = f"{PROJ}_Reciclagem1_{kind}.tex"
        if kind.startswith("Relat") or kind.startswith("Report"):
            txt = build_report(lang)
        elif kind.startswith("Poster"):
            txt = build_poster(lang)
        else:
            txt = build_lessons(lang)
        txt = mark_current_revision(txt, name)
        (TEX_OUTPUT / name).write_text(txt, encoding="utf-8")
        print("ok", name, len(txt))


if __name__ == "__main__":
    main()
