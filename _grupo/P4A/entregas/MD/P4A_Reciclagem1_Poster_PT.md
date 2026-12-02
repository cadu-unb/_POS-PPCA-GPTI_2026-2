# Guia sob medida para projetos de gêmeos digitais da Reciclagem 1 (cooperativas de catadores)

**Grupo SIPA Privacidade 2 · Componente R3 (RSRSR3-CC / DSRSR3-CC) · Código 3p2 / 3R31**  
**Integrantes:** Filipe Alves de Sousa, Emanuel Brandão de Galvão Correia, Ruben Isaac Dias da Silva e Carlos Eduardo da Silva Papa · **Professores:** Dr. João Mello da Silva e Dr. Edison Ishikawa · PPCA/UnB, Gestão de Projetos de TI

**Ideia central:** o PMBOK 8 dá a estrutura de gestão; o R3 exige escolhas próprias. Este guia mostra **o que adotar, ajustar, combinar ou acrescentar** em projetos de gêmeo digital de cooperativas, com responsável e evidência [1].

## 1. O problema

Na triagem manual, a cooperativa conhece em geral só o peso total do dia; reagir à variabilidade do fluxo é difícil. O gêmeo digital ajuda, mas traz dados de cooperados, imagens e retorno de informação por rota. Os catadores são **usuários e decisores**, não alvos de vigilância [2, 3].

## 2. Como o guia foi feito

PMBOK 8 (7 domínios, 40 processos, 6 princípios, 5 áreas de foco, *tailoring*) **+** lente SIPA. A consolidação GPH.SIPA (P3C) **não estava disponível**: usamos base de trabalho com rótulos de condição — **[PMI]** oficial · **[P3A]** processos de Privacidade propostos pelo grupo (P1–P8) · **[LENTE]** S, I e A como critérios · **[ADAPT]** escolha do guia.

## Figura P1 — Das características do R3 às decisões

<!-- Composição futura: três colunas. Esquerda: seis características do R3 (autogestão; inclusão produtiva; dados pessoais; baixa maturidade digital; rede multiorganizacional; evolução por configurações DSQ). Centro: cartão turquesa "tailoring": adicionar · modificar · remover · combinar · alinhar. Direita: faixa D1–D10 com três losangos G1, G2, G3. Azul escuro = PMBOK 8; turquesa = adaptação do guia. Texto alternativo: características do R3 filtradas por tailoring resultam em dez decisões com três gates. -->

```mermaid
flowchart LR
    C["Características do R3<br/>autogestão · inclusão produtiva<br/>dados pessoais · rede · DSQ"] --> T(("TAILORING<br/>A · M · R · C · L"))
    T --> D["10 decisões D1–D10<br/>G1 vale iniciar · G2 pode coletar · G3 avançar"]
    classDef core fill:#c8f0ec,stroke:#087f8c,stroke-width:3px,color:#064f57
    classDef el fill:#e8f1fa,stroke:#17365d,stroke-width:2px,color:#17365d
    class T core
    class C,D el
```

## 3. Três escolhas que definem o "sob medida"

| Característica do R3 | Escolha do guia | Prática | Evidência |
| --- | --- | --- | --- |
| Assembleia decide; dados são da cooperativa | Decisão humana em gates; agentes de IA **recomendam, não ordenam** | *Initiate Project or Phase*; *Assess and Implement Changes* [PMI] | Registro de gates; trilha de auditoria |
| Inclusão produtiva é filtro de projeto | Escopo com exclusões: **sem ranking nem vigilância individual** | *Define Scope* [PMI] | Lista de exclusões; critérios de aceitação |
| Imagem e dados de produção são risco à pessoa | **RIPD antes da câmera** (DSQ2); agregação por posto; processamento local | P1–P8 [P3A] | Inventário; RIPD; plano de controles |

## Figura P2 — As dez decisões e os gates

```mermaid
flowchart LR
    IN["IN · D1 delimitar e decidir<br/>D2 partes interessadas e titulares"] --> G1{{"G1 vale iniciar?"}}
    G1 --> PL["PL · D3 escopo · D4 privacidade e impacto<br/>D5 prazo, custo, recursos<br/>D6 riscos · D7 comunicação"]
    PL --> G2{{"G2 pode coletar dados / instrumentar?"}}
    G2 --> EX["EX · D8 executar, qualidade, direitos"]
    EX --> MC["MC · D9 monitorar, mudar, avançar"]
    MC --> G3{{"G3 avançar de DSQ?"}}
    G3 --> CL["CL · D10 transitar e encerrar"]
    MC -. mudança relevante .-> PL
```

Cada decisão tem ficha: objetivo, quando, responsável, entradas, ações, saídas, critério e motivo da adaptação. **17 escolhas** de adaptação cobrem as cinco operações do PMBOK 8.

## 4. SIPA no R3

**S** indicadores de desvio de aterro e renda no critério de aceitação · **I** prontidão tecnológica por DSQ (câmera < registro) · **P** processos P1–P8, inventário, RIPD · **A** gates com critério de risco e benefício. Privacidade tem processos próprios; S, I e A entram como lentes até a P3C.

## 5. Exemplo percorrido (cenário hipotético)

A cooperativa fictícia CH-1 avalia passar de registro (DSQ1) à **sombra instrumentada com câmera (DSQ2)**. O guia pede: G1 com alternativa de amostragem manual → inventário de imagens → escopo sem ranking → **RIPD e controles (G2)** → orçamento com custo de privacidade → riscos com gatilhos → painel de transparência → recomendação do agente só vira ordem com aprovação → G3 → destino das imagens. **Não há implantação real.**

## 6. O que vem a seguir

O exemplo indica o projeto-candidato para os marcos iniciais da próxima entrega: implantar uma DSQ em uma cooperativa-piloto (necessidade, *business case*, benefícios, termo de abertura, plano de gestão).

**Limites:** guia documental; não aplicado em campo; sem a P3C; bases legais e necessidade de RIPD dependem de análise jurídica; não é extensão oficial do PMI.

**Referências:** [1] PMI. *PMBOK Guide*, 8. ed., 2025. [2] Grupo Reciclagem 1 / Privacidade 2. P2A, 2026. [3] Grupo Reciclagem 1 / Privacidade 2. P2B, 2026. [4] Grupo Privacidade 2. P3A, 2026.

<!-- AVISO-IA:INICIO -->
*Uso de IA: IA generativa (Claude Sonnet 5.5) apoiou estruturação, tabelas e tradução; o grupo é responsável pelo conteúdo (CNPq, 2026). Adicionalmente, OpenAI Codex (modelo GPT-6) apoiou a revisão visual dos diagramas, os ajustes de LaTeX e a conferência dos PDFs desta entrega.*
<!-- AVISO-IA:FIM -->
