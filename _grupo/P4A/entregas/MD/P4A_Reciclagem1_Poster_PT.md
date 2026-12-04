# GPH.SIPA/RSRSR3-CC: guia sob medida para projetos de gêmeos digitais da Reciclagem 1 (cooperativas de catadores)

**Grupo SIPA Privacidade 2 · Componente R3 (RSRSR3-CC / DSRSR3-CC) · Código 3p2 / 3R31**  
**Integrantes:** Filipe Alves de Sousa, Emanuel Brandão de Galvão Correia, Ruben Isaac Dias da Silva e Carlos Eduardo da Silva Papa · **Professores:** Dr. João Mello da Silva e Dr. Edison Ishikawa · PPCA/UnB, Gestão de Projetos de TI

**Ideia central:** o PMBOK 8 dá a estrutura de gestão; o R3 exige escolhas próprias. Este guia mostra **o que adotar, ajustar, combinar ou acrescentar** em projetos de gêmeo digital de cooperativas, com responsável e evidência [1].

## 1. O problema

Na triagem manual, a cooperativa conhece em geral só o peso total do dia; reagir à variabilidade do fluxo é difícil. O gêmeo digital ajuda, mas traz dados de cooperados, imagens e retorno de informação por rota. Os catadores são **usuários e decisores**, não alvos de vigilância [2, 3].

## 2. Como o guia foi feito

PMBOK 8 (7 domínios, 40 processos, 6 princípios, 5 áreas de foco, *tailoring*) **+** consolidação GPH.SIPA (P3C [5]: 23 processos, entre eles **PV01–PV08**). Quatro passos de adaptação do PMBOK 8: **1** abordagem inicial (híbrida por DSQ) · **2** adaptar para a organização (17 escolhas; P3C com teste de não redundância) · **3** adaptar para o projeto (dez decisões, três gates) · **4** melhoria contínua (revisão e gatilhos). Rótulos: **[PMI]** oficial · **[P3C]** proposta acadêmica consolidada · **[ADAPT]** escolha do guia.

**Extensão PMBOK** (quatro prescrições da P3A [7], distintas do *tailoring*): necessidade · critérios de desenvolvimento · publicação e formato · desenvolvimento e manutenção. **O guia como sistema (F/S/P/C):** orientar decisões · 4 concentrações, 11 domínios, matriz, fichas e gates · delimitar, adaptar, planejar, executar, monitorar, encerrar, aprender · PMBOK 8, P3C, cooperativa, SRS, LGPD. **PISO** lê o valor: procura (D1–D2) → industrialização (D3–D7) → solução (D8–D9) → oferta (D10). A cooperativa é uma organização que aprende e ensina; o guia regula o nível *projeto* (operação, projeto, programa, portfólio).

## Figura P1 — Das características do R3 às decisões

<!-- Composição futura: três colunas. Esquerda: seis características do R3 (autogestão; inclusão produtiva; dados pessoais; baixa maturidade digital; rede multiorganizacional; evolução por configurações DSQ). Centro: cartão turquesa "tailoring": adicionar · modificar · remover · combinar · alinhar. Direita: faixa D1–D10 com três losangos G1, G2, G3. Azul escuro = PMBOK 8; turquesa = adaptação do guia. Texto alternativo: características do R3 filtradas por tailoring resultam em dez decisões com três gates. -->

```mermaid
flowchart LR
    C["Características do R3<br/>autogestão · inclusão produtiva<br/>dados pessoais · rede · DSQ"] --> T(("TAILORING<br/>A · M · R · C · L"))
    T --> D["10 decisões D1–D10<br/>G1 iniciar · G2 dados pessoais/câmera · G3 avançar"]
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
| Imagem e dados de produção são risco à pessoa | **RIPD antes da câmera** (DSQ2); agregação por posto; processamento local | PV01–PV08 [P3C] | Inventário; RIPD; plano de controles |

## Figura P2 — As dez decisões e os gates

```mermaid
flowchart LR
    IN["IN · D1–D2<br/>iniciar e identificar"] --> G1{{"G1 vale iniciar?"}}
    G1 --> PL["PL · D3–D7<br/>planejar"]
    PL --> G2{{"G2 dados ou câmera?"}}
    G2 --> EX["EX · D8<br/>executar"]
    EX --> MC["MC · D9<br/>monitorar e mudar"]
    MC --> G3{{"G3 avançar?"}}
    G3 --> CL["CL · D10<br/>transitar e encerrar"]
    MC -. replanejar .-> PL
```

Cada decisão tem ficha: objetivo, quando, responsável, entradas, ações, saídas, critério e motivo da adaptação. Mudanças relevantes retornam ao planejamento. **17 escolhas** de adaptação cobrem as cinco operações do PMBOK 8.

## 4. SIPA no R3

**S** indicadores de desvio de aterro e renda no critério de aceitação (SU03/SU04) · **I** prontidão tecnológica por DSQ (câmera < registro; I03/I04) · **P** processos PV01–PV08, inventário, RIPD · **A** gates com critério de risco e benefício (A01–A04, dispensáveis se os registros nativos bastam). Privacidade tem os oito processos da P3C; S, I e A entram como complementos seletivos, sob o teste de não redundância [5].

## 5. Exemplo percorrido (cenário hipotético)

A cooperativa fictícia CH-1 avalia passar de registro (DSQ1) à **sombra instrumentada com câmera (DSQ2)**. O guia pede: G1 com alternativa de amostragem manual → inventário de imagens → escopo sem ranking → **RIPD e controles (G2)** → orçamento com custo de privacidade → riscos com gatilhos → painel de transparência → recomendação do agente só vira ordem com aprovação → G3 → destino das imagens. **Não há implantação real.**

## 6. O que vem a seguir

O exemplo da DSQ2 indica por que avaliar primeiro a **DSQ1 (registro e visibilidade)** como projeto-candidato em uma cooperativa-piloto. A próxima entrega explicita necessidade, *business case*, benefícios, termo de abertura e plano de gestão.

**Limites:** guia documental; não aplicado em campo; a P3C é proposta acadêmica, com Análise de Negócios provisória; relatório no formato do PMBOK 6, item 4.7.3.3; bases legais e exigência legal de RIPD dependem do caso concreto; o guia exige RIPD para DSQ2 com câmera; não é extensão oficial do PMI.

**Referências:** [1] PMI. *PMBOK Guide*, 8. ed., 2025. [2] Grupo Reciclagem 1 / Privacidade 2. P2A, 2026. [3] Grupo Reciclagem 1 / Privacidade 2. P2B, 2026. [4] Colégio de Privacidade. P3B, 2026. [5] Coordenação da P3C. GPH.SIPA, 2026. [6] PMI. *PMBOK Guide*, 6. ed., 2017. [7] Grupo Privacidade 2. P3A, 2026.

<!-- AVISO-IA:INICIO -->
*Uso de IA: Claude Sonnet 5.5 e OpenAI Codex (GPT-6) apoiaram a elaboração e a revisão desta entrega; o grupo é responsável pelo conteúdo (CNPq, 2026).*
<!-- AVISO-IA:FIM -->
