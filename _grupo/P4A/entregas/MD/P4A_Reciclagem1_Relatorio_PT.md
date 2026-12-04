# Guia de gestão de projetos sob medida para gêmeos digitais da Reciclagem 1 (R3, cooperativas de catadores): extensão GPH.SIPA aplicada ao PMBOK 8

**Grupo SIPA:** Privacidade 2 · **Componente:** Reciclagem 1 (R3) via cooperativas de catadores (RSRSR3-CC / DSRSR3-CC) · **Código:** 3p2 / 3R31  
**Integrantes:** Filipe Alves de Sousa, Emanuel Brandão de Galvão Correia, Ruben Isaac Dias da Silva e Carlos Eduardo da Silva Papa  
**Professores:** Dr. João Mello da Silva e Dr. Edison Ishikawa  
**Natureza:** guia reutilizável de gestão de projetos, sob medida para o componente R3, elaborado como extensão acadêmica do PMBOK 8. Não é publicação do PMI.

## Resumo

Este relatório propõe um guia de gestão de projetos para gêmeos digitais da Reciclagem 1 (R3), componente do sistema de resíduos sólidos em que cooperativas de catadores fazem coleta seletiva, triagem, transformação e comercialização. O guia parte do PMBOK 8 (sete domínios, 40 processos, seis princípios, cinco áreas de foco e adaptação sob medida) e o estende com a lente SIPA — sustentabilidade, inovação, privacidade e análise de negócios com decisões ajustadas a riscos. A consolidação GPH.SIPA (P3C, de 25/11/2026) — quatro domínios SIPA, 23 processos candidatos, 31 interfaces, cinco fluxos de coerência e regra de não redundância — é aplicada ao R3, com os oito processos de Privacidade na ordem consolidada (PV01–PV08), e cada elemento é marcado pela sua condição. A elaboração segue os quatro passos do processo de adaptação do PMBOK 8 (selecionar a abordagem inicial, adaptar para a organização, adaptar para o projeto e implantar a melhoria contínua), e o relatório adota o formato de Relatório Final do PMBOK 6 (item 4.7.3.3). A contribuição central é uma matriz que liga **característica do R3 → escolha de adaptação → prática PMBOK 8/SIPA → responsável → evidência**, e dez decisões de gestão ao longo do projeto, cada uma com objetivo, condição de uso, responsável, entradas, ações, saídas, critério de decisão e motivo da adaptação. Um cenário hipotético — decidir a introdução de câmera na esteira de uma cooperativa — percorre o guia da necessidade às verificações e indica o que alimentará a entrega seguinte (marcos iniciais do projeto). O trabalho é documental: não relata implantação, medição nem validação em campo.

**Palavras-chave:** gêmeo digital; reciclagem via cooperativas; catadores; PMBOK 8; adaptação sob medida; GPH.SIPA; privacidade; LGPD.

## 1. Objeto, fonte e método

**Pergunta central.** Como gerir, com práticas do PMBOK 8 e da extensão SIPA, projetos de gêmeos digitais para a Reciclagem 1, considerando as características do sistema real que eles representam?

**Objeto.** Um guia **reutilizável por projetos do componente R3**: diz quais práticas adotar, ajustar, combinar ou acrescentar, em que condições e com quais evidências. Um projeto específico e seus marcos iniciais são assunto de entrega posterior; aqui, o projeto aparece apenas como cenário demonstrativo (§8).

**Fontes.** (i) PMBOK 8, *Standard* e *Guide* [1] — fonte oficial; usada por seções, tabelas e figuras, sem reprodução extensa. (ii) Descrições do componente produzidas pelo grupo: o relatório da P2A (gêmeo real e digital do R3) e a consolidação da P2B, que reúne Mobilizador Digital (DM), Reciclagem (R3) e Aterro (D) [2, 3], apoiadas na abordagem sistêmica de função, estrutura, processo e contexto [12] e nas tabelas de capacidades do *Digital Twin Consortium* [13]. (iii) Consolidação GPH.SIPA da P3C [16], com o relatório do colégio de Privacidade da P3B [15] (origem dos processos PV01–PV08), a proposta de domínio Privacidade da P3A do grupo [4] e a síntese do PMBOK 8 da P3D [5]. (iv) Material da disciplina sobre os domínios SIPA (Agenda 2030, Manual de Oslo, Frascati e níveis de prontidão tecnológica, LGPD/GDPR/NIST, *Guide to Business Analysis* e ISO 31000) [6]. (v) Normas e literatura citadas nas referências. (vi) Para o formato do relatório final, o PMBOK 6, item 4.7.3.3 [17], conforme orientação do professor.

**Base: a P3C consolidada.** A consolidação GPH.SIPA (P3C), entregue em 25/11/2026 [16], é a fonte que este guia aplica ao R3. Ela é **proposta acadêmica**: processos, códigos e interfaces não alteram o PMBOK 8, e a arquitetura de Análise de Negócios (H4E) é provisória. Onde a P3C admite dispensar um complemento, o guia aplica sua regra de não redundância (§3.2). A versão anterior desta entrega usava os processos P1–P8 da P3A do grupo; eles foram substituídos por **PV01–PV08, na ordem consolidada** (§7.1), e as lacunas e conflitos que restam estão na §3.3.

**Tabela 1 — Rótulos de condição de cada elemento do guia.**

| Rótulo | Significa | Pode ser apresentado como |
| --- | --- | --- |
| **[PMI]** | Prática, processo ou conceito do PMBOK 8, conferível por seção | Oficial |
| **[P3C]** | Processo, interface, fluxo ou regra da consolidação GPH.SIPA [16] (S+, I+, P+ e A+), com código de origem; a Privacidade vem do colégio P3B [15] e, antes, da P3A do grupo [4] | Proposta acadêmica; não altera o PMBOK 8 |
| **[R3]** | Fato ou premissa sobre o componente, vindo da P2A/P2B | Descrição do grupo |
| **[ADAPT]** | Escolha de adaptação feita por este guia | Decisão do grupo, justificada e rastreável |

**Método.** Para cada elemento do PMBOK 8 e da base SIPA, perguntamos: (1) o que a característica do R3 exige de gestão? (2) qual prática existente responde? (3) a resposta é mantida, modificada, combinada, acrescentada ou dispensada (as cinco operações do *Guide*, cap. 3 [1])? (4) quem decide e que evidência prova que a decisão foi tomada? A resposta alimenta a matriz da §4 e as fichas da §5. Termos originais em inglês aparecem em itálico; traduções são de trabalho, não autorizadas pelo PMI.

**Quatro passos.** A elaboração segue o processo de adaptação do PMBOK 8, de quatro passos [1, *Guide* §3.4], aplicados ao R3 como mostra a Tabela 1a.

**Tabela 1a — Os quatro passos do processo de adaptação do PMBOK 8 na elaboração deste guia.**

| Passo [1, *Guide* §3.4] | O que o PMBOK 8 pede | Como foi feito neste guia | Onde |
| --- | --- | --- | --- |
| 1. Selecionar a abordagem inicial | Escolher a abordagem (preditiva, adaptativa ou híbrida) com um filtro de adequação: cultura, equipe e fatores do projeto | Variáveis do *Guide* lidas para o R3; abordagem **híbrida por configuração DSQ** | §4.1, §4.2 |
| 2. Adaptar para a organização | Adicionar, remover e reconfigurar elementos para a organização, alinhando-os a programa e portfólio | A "organização" é o R3 (cooperativas e rede): 17 escolhas pelas cinco operações; **P3C aplicada** com teste de não redundância; alinhamento ao programa P3RD e ao portfólio AEDR | §3, Tabela 4, §6, §7 |
| 3. Adaptar para o projeto | Ajustar por porte, criticidade e outros fatores do projeto | Dez fichas de decisão (D1–D10) com três gates; critérios por DSQ; cenário percorrido; insumo da P4B | §5, §8 |
| 4. Implantar a melhoria contínua | Inspecionar e adaptar, com diagnósticos | Lista de verificação, gatilhos para reabrir linhas da Tabela 4 e doze pendências da P3C; **recomendação de uso: nenhuma melhoria foi implantada** | §9, §10 |

**Quatro prescrições para elaborar uma extensão.** A P3C também retomou os quatro aspectos pedidos para justificar e organizar uma extensão PMBOK: caracterização da necessidade (CN), critérios de desenvolvimento (CD), publicação e formato (PF), desenvolvimento e manutenção (DM) [4, 16]. Eles orientam o **conteúdo e a governança da extensão acadêmica**; não são os quatro passos de *tailoring* do PMBOK 8, que orientam sua **aplicação** a uma organização e a um projeto. A Tabela 1b documenta a repetição dessas prescrições para este guia R3.

**Tabela 1b — Quatro prescrições de elaboração da extensão PMBOK retomadas da P3C [4, 16].**

| Prescrição | Aplicação ao guia R3 | Evidência e limite |
| --- | --- | --- |
| 1. CN — caracterização da necessidade | A gestão genérica não explicita as decisões sobre autogestão, inclusão produtiva, evolução DSQ e danos a titulares no R3 | Problema e fronteiras (§§1–2); necessidade documentada, sem verificação em campo |
| 2. CD — critérios de desenvolvimento | Usar vocabulário de processos, responsáveis, entradas, ações, saídas e evidências; rastrear cada inclusão à P3C e testar necessidade, suficiência e proporcionalidade antes de criar mecanismo | Rótulos da Tabela 1; Tabelas 3–5; teste de não redundância (§3.2) |
| 3. PF — publicação e formato | Publicar como guia acadêmico reutilizável, com matriz de escolhas, fichas D1–D10, três portões e exemplos; distinguir [PMI], [P3C], [R3] e [ADAPT] e informar versão e limites | Este relatório, pôster e lições; proposta do grupo, sem endosso do PMI |
| 4. DM — desenvolvimento e manutenção | Submeter a revisão dos quatro domínios SIPA e de representantes da cooperativa; testar em projetos de perfis distintos; registrar mudanças quando P3C, normas ou evidências mudarem | §§3.3, 9.3 e 10; plano de validação, ainda não executado |

**Formato do relatório.** O relatório segue o formato adaptado de Relatório Final do PMBOK 6, item 4.7.3.3 [17], como a P3C [16]: oito categorias (descrição resumida; escopo e critérios; qualidade; custo; validação do produto final; cronograma e benefícios; necessidade motivadora; riscos e problemas), tratadas na §11, com fatos, estimativas e benefícios futuros separados.

**Limites do método.** Não houve coleta de dados em cooperativa nem entrevista; as características do R3 vêm de documentos do grupo. O PMBOK 8 afirma que entradas e saídas dos capítulos 4 e 5 do *Guide* são exemplos, não exigências [1]; o mesmo vale para as entradas e saídas das fichas deste guia.

## 2. Delimitação do componente R3, real e digital

### 2.1 O que é o R3

O R3 pertence ao sistema de resíduos sólidos (SRS), que compõe o programa P3RD (prevenção, redução, mobilizador digital, reúso, reciclagem e descarte) dentro do portfólio de saneamento básico AEDR (água, esgoto, drenagem e resíduos) [3]. É um **sistema aberto com propósito** [R3]: a reciclagem de resíduos secos por cooperativas de catadores, com participação ativa dos próprios catadores como usuários e decisores, não como objetos de monitoramento.

**Escala de contexto** [R3, conforme P2B]: a coleta seletiva do Distrito Federal recolheu mais de 53 mil toneladas de resíduos secos em 2023; em 2024, o governo distrital mantinha 42 contratos com 31 organizações e 1.004 catadores; os valores anuais contratados passaram de R$ 14 milhões para R$ 53 milhões entre 2019 e 2023. Esses números dão ordem de grandeza e não descrevem uma cooperativa específica.

### 2.2 Função, estrutura, processo e contexto (FSPC)

**Tabela 2 — Quadro do componente R3: gêmeo real e gêmeo digital.** *Fonte: P2A e P2B [2, 3], condensado.*

| Dimensão | Gêmeo real (RSRSR3-CC) | Gêmeo digital (DSRSR3-CC) |
| --- | --- | --- |
| **Função** | Reciclar resíduos secos via cooperativas em quatro grupos funcionais: C1 coleta seletiva, T1 triagem, T2 transformação (organizacional e material) e C2 comercialização. Resultados: desvio de aterro, trabalho e renda, retorno de materiais à cadeia, educação ambiental. | Monitorar, prever, simular, recomendar e comprovar o desempenho de C1 a C2; gerar e atualizar as configurações de referência DSQ(k). |
| **Estrutura** | Cooperativas, galpões, esteiras, prensas, balanças, veículos, equipamentos de proteção, estatuto e assembleias, regras de rateio, contratos com o SLU, compradores, indústria, geradores, universidade. | Dados de pesagem, fluxo, composição, ambiente e mercado (balança conectada, sensor, *encoder*, câmera da esteira, celulares); ontologia de materiais, regras de negócio, modelos de simulação; quatro agentes de IA (A1–A4); APIs e acordos de dados com SLU, Sinir, compradores e outros gêmeos. |
| **Processo** | Sequência C1 → T1 → T2 → C2, com fluxos de material, informação e dinheiro. Perda de informação nas passagens: o que chega é conhecido só no agregado; a produção da triagem só aparece na pesagem de fardos; a venda é registrada sem ligação com a composição de entrada. | Ciclo perceber → compreender → decidir → agir → aprender, sincronizado com o real na frequência que cada decisão exige; evolução por cadeia de configurações DSQ1, DSQ2, DSQ3, DSQn (tabela de configurações abaixo). |
| **Contexto** | Recuperação de resíduos via cooperativas (C0); SRS (C1); programa P3RD (C2); portfólio AEDR (C3). PNRS, Decreto 10.936/2022, Decreto 11.413/2023 (certificados no âmbito da logística reversa) e Decreto 11.414/2023 (Programa Pró-Catadoras e Pró-Catadores) [9]. | Mesmo contexto, com a LGPD condicionando o tratamento de dados pessoais, conectividade e energia limitadas no galpão, e governança dos dados pela cooperativa. |

**O próprio guia como sistema F/S/P/C.** A Tabela 2 caracteriza os dois sistemas que um projeto representa. O guia é um **terceiro sistema, de gestão**: sua **função** é orientar escolhas proporcionais e verificáveis para projetos de gêmeo digital R3; sua **estrutura** reúne fontes PMBOK 8/P3C/P2, matriz de 17 escolhas, dez fichas D1–D10, portões G1–G3, responsáveis e registros; seu **processo** parte da necessidade e do diagnóstico F/S/P/C, seleciona práticas, decide nos portões, produz evidências, monitora mudanças e revisa o guia; seu **contexto** é a cooperativa e a rede R3, sob P3RD/AEDR, condições de recursos, LGPD e interfaces DM–R3–D. A P4B é o primeiro uso documental desse sistema; sua efetividade operacional ainda requer teste com uma cooperativa.

**Relação interpretativa com PISO.** A sequência **Procura, Industrialização, Solução e Oferta** da disciplina [4, 6, 16] ajuda a verificar o valor do guia: **Procura** explicita a necessidade dos cooperados antes de coletar dados (D1–D3); **Industrialização** dimensiona recursos, competências, dados e controles antes da implantação (D4–D7); **Solução** executa e verifica o incremento DSQ (D8–D9); **Oferta** entrega o gêmeo à operação com aceite, transparência e destino dos dados (D10). PISO é uma lente de leitura da cadeia de valor, não uma nova sequência obrigatória de processos do PMI nem substituto das cinco áreas de foco.

**Configurações implementáveis** [R3, P2B]. O gêmeo evolui por uma cadeia de configurações, cada uma compatível com o estado do real em seu instante:

| Configuração | Nível de integração | Critério para avançar | Gestão |
| --- | --- | --- | --- |
| DSQ1 — registro e visibilidade | Modelo → sombra | Registros completos e conferidos por período a definir | Projeto de implantação; operações |
| DSQ2 — sombra instrumentada | Sombra | Simulação calibrada com erro aceitável (meta a definir) | Projeto |
| DSQ3 — gêmeo em rede | Gêmeo | Acordo entre cooperativas e com o SLU | Programa P3RD |
| DSQn — referência do futuro desejado | Gêmeo | Revisão contínua das metas com as cooperativas | Portfólio AEDR |

**Agentes de IA** [R3, P2B]: A1 assistente da cooperativa (responde, não decide); A2 pesagem, estoque e prestação de contas (trilha de auditoria; divergências validadas por pessoa); A3 planejamento e otimização (recomenda, não ordena; aprovação da coordenação ou da assembleia); A4 rede de cooperativas, MAGS (aprendizado federado, sem troca de dados brutos).

### 2.3 Atores e fronteiras

| Ator | Papel em relação ao R3 | Posição para o projeto |
| --- | --- | --- |
| Cooperados e catadores | Executam C1–T2; usuários e decisores do gêmeo; **titulares de dados** | Parte interessada principal e titular |
| Coordenação e assembleia da cooperativa | Governança interna; decide sobre mudanças; dona dos dados | Autoridade de decisão local |
| SLU (poder público) | Contrata, fiscaliza e recebe prestação de contas | Parte interessada de governança e de dados |
| Compradores e indústria | Compram reciclados; recebem registros de comercialização | Parte interessada externa |
| Geradores e moradores | Separam na origem; endereço e rota tratados pelo gêmeo do DM | Titulares **fora** do R3 |
| Mobilizador Digital (DM) | Origem; recebe de volta a qualidade da separação por rota | Interface de dados (R3 → DM) |
| Aterro (D) | Recebe rejeito e suportes físicos | Interface de material e de destino de dados |
| Universidade e equipe do projeto | Desenvolve e implanta o gêmeo | Equipe e fornecedor |
| ANPD e encarregado de dados | Autoridade e função de privacidade | Parte interessada de conformidade |

**Fronteira do guia.** Entra: projetos que concebem, implantam, evoluem ou encerram um gêmeo digital (qualquer DSQ) para o R3. Fica fora: a operação diária do galpão (escala, alocação na esteira), que o R3 trata como *operações*, e os projetos dos outros componentes (DM, R2, DS), com os quais só se definem **interfaces**.

### 2.4 Fluxos de material, de dados e interfaces

**Figura 1 — Fluxos do R3 e interfaces com DM e D.** Setas contínuas: material, vindo dos geradores e encaminhado ao aterro quando rejeito. Setas tracejadas: informação, inclusive a interface com o DM. Cenário de gestão, não fluxo auditado. *Elaboração própria com base em [2, 3].*

<!-- Diagrama: quatro blocos C1 → T1 → T2 → C2 no R3. Geradores enviam material a C1; DM envia informação de cadastro e rota, e recebe qualidade por rota. T1 envia rejeito ao aterro. R3 envia prestação de contas ao SLU e C2, registros de venda aos compradores. Texto alternativo: material dos geradores percorre C1–T1–T2–C2; o DM é interface de informação. -->

```mermaid
flowchart LR
    G["Geradores / moradores"] -->|material separado| C1
    DM["DM · Mobilizador<br/>cadastro, rota"] -. cadastro e rota .-> C1
    subgraph R3["R3 · cooperativa"]
        C1["C1 coleta"] --> T1["T1 triagem"] --> T2["T2 transformação"] --> C2["C2 comercialização"]
    end
    T1 -->|rejeito| D["D · Aterro"]
    R3 -. qualidade por rota .-> DM
    R3 -. prestação de contas .-> SLU["SLU"]
    C2 -. registros de venda .-> B["Compradores"]
```

**Dados pessoais que atravessam o R3** [R3, hipóteses do inventário da P2B; bases legais a validar com o encarregado]: cadastro de cooperados; produção por posto e turno; imagens da esteira; movimento, postura ou biometria (apenas estudos voluntários de ergonomia); endereço de moradores (tratado pelo DM, compartilhamento mínimo). Dois pontos de cruzamento merecem atenção: o retorno da qualidade por rota (quanto menor a rota, mais próxima do domicílio) e os agentes A4, que coordenam a rede.

### 2.5 Premissas usadas

1. O guia vale para projetos cujo produto é um gêmeo digital (qualquer DSQ) de uma cooperativa ou de uma rede de cooperativas do R3.
2. Os dados pertencem à cooperativa; a decisão final sobre mudanças de operação é humana (coordenação ou assembleia).
3. Não se presume que haja patrocinador, orçamento, medições ou autorização reais; quando aparecerem, serão registrados como fato novo.
4. Não se presume que todo sensor processe dado pessoal; o inventário (PV01) decide.
5. A inclusão produtiva dos catadores é filtro de projeto: automação total da triagem está fora do horizonte do componente [R3].

## 3. Leitura da consolidação GPH.SIPA (P3C)

### 3.1 O que o PMBOK 8 fornece

O PMBOK 8 reúne seis princípios (1AHV visão holística; 2FOV foco em valor; 3QPD qualidade embutida; 4BAL liderança responsável; 5SPA sustentabilidade integrada; 6BEC cultura empoderada), cinco áreas de foco (iniciação, planejamento, execução, monitoramento e controle, encerramento) e sete domínios de desempenho com 40 processos: Governança (9), Escopo (6), Cronograma (3), Finanças (4), Partes Interessadas (7), Recursos (5) e Riscos (6) [1, 5]. O capítulo 3 do *Guide* trata da adaptação: o que adaptar (ciclo de vida e abordagem, processos, engajamento), cinco operações sobre processos (adicionar, modificar, remover, combinar, alinhar), um processo de quatro passos (Tabela 1a) e diagnósticos para reavaliar escolhas [1, *Guide* cap. 3].

O PMBOK 8 **não menciona gêmeo digital** [5]. Ele fornece a estrutura de gestão; a especificidade do R3 e do gêmeo vem deste guia.

### 3.2 O que a P3C acrescenta

**Tabela 3 — Elementos da consolidação GPH.SIPA (P3C), fonte e decisão de uso no R3.**

| Elemento | Fonte e rótulo | Decisão no R3 | Motivo |
| --- | --- | --- | --- |
| Sete domínios e 40 processos | PMBOK 8 [PMI] | **Mantidos** como esqueleto; aplicados por *tailoring*, não integralmente | O R3 tem projetos pequenos e incrementais; processo demais custa caro [1] |
| Seis princípios | PMBOK 8 [PMI]; relações textuais com S, I, P e A [P3C] | **Mantidos** como critérios de decisão; 5SPA e 4BAL **reforçados** pelo contexto de catadores | Inclusão e sustentabilidade são o propósito do componente |
| Cinco áreas de foco | PMBOK 8 [PMI] | **Mantidas**; ciclo repetido a cada configuração DSQ | Cada DSQ é um incremento com início, planejamento, execução, controle e fecho |
| Quatro concentrações (CO, BI, ME, WH) | P3C [P3C]; agrupamento da disciplina, não taxonomia do PMI | **Mantidas** para organizar a leitura | Facilitam a integração entre os domínios SIPA |
| Privacidade P+, concentração WH/Quem: oito processos PV01–PV08 | P3C [P3C]; origem no colégio P3B-P [15], que unificou DS1, R31 (P1–P8 da P3A do grupo) e DM1 | **Acrescentados** como processos de projeto, com gates, **na ordem consolidada**; **combinados** a Partes Interessadas e Riscos | Dados de cooperados, imagens e moradores; o RIPD precede DSQ2 [R3]; PV08 fecha o encerramento |
| Inclusões e alterações nos 13 processos de Partes Interessadas e Riscos | P3B-P, §8 [15] [P3C] | **Modificados** conforme Tabela 8 | Titulares fora do projeto; dano à pessoa como critério de risco |
| Sustentabilidade S+, concentração BI/Nascimento: SU01–SU07 | P3C [P3C] | **Aplicados seletivamente:** SU03 e SU04 (requisito, indicador e linha de base no escopo e no cronograma), SU06 e SU07; SU01, SU02 e SU05 só se o projeto exigir | A função do R3 é sustentável; falta torná-la mensurável no projeto sem duplicar a estrutura analítica |
| Inovação I+, concentração ME/Meios: I01–I04 | P3C [P3C] | **Aplicados:** I01 e I02 (perfil e plano por DSQ), I03 (fundos e capacidades por estágio), I04 (portão de prontidão: recomenda, a Governança decide); execução e encerramento ficam nos processos nativos | Cada DSQ tem maturidade diferente; I+ não cria processo em execução nem em encerramento |
| Análise de Negócios A+, concentração CO/Consolidação: A01–A04 (arquitetura H4E provisória) | P3C [P3C]; minuta V04 | **Aplicados como complemento condicional:** A01 em G1, A02 no plano, A03 em mudança material e em G3, A04 no encerramento; **dispensáveis** se o *business case*, o plano integrado e os registros nativos bastam | O guia precisa dizer quando vale iniciar e avançar; a P3C não cria nova alçada de aprovação |
| 31 interfaces em seis pares e cinco fluxos F04-01 a F04-05 | P3C, §§13–14 [P3C] | **Aplicados** como pontos de checagem entre domínios (Tabela 5a) | Troca de informação entre S, I, P e A sem processo novo |
| Teste de não redundância e regra de veto | P3C, §15 [P3C] | **Adotados** como filtro das 17 escolhas e dos complementos | Evita burocracia numa cooperativa com pouca folga |
| Gêmeo do sistema e gêmeo do projeto | P2B; P3A [R3] | **Acrescentada** a regra de dois níveis: o gêmeo do sistema alimenta o registro de riscos do projeto | Projeto de gêmeo gera e consome dados sobre si mesmo |

**Teste de não redundância.** Antes de incorporar um elemento da P3C, o guia pergunta: há necessidade documentada no R3? O PMBOK 8 já não a cobre? Há vínculo com responsabilidades e saídas existentes? O ganho compensa o custo do mecanismo [16, §15]? Quando o processo nativo basta, registra-se a dispensa e nenhuma saída SIPA nova é exigida.

### 3.3 Lacunas e conflitos a validar

1. **Proposta acadêmica.** A P3C não altera o PMBOK 8; os 23 processos e os códigos globais são propostas. Os códigos globais da P3B (por exemplo, IN03/PV01) foram reatribuídos na P3C (IN06/PV01); este guia usa os códigos de origem (SU, I, PV, A) e, na Tabela 6, o código global provisório da P3C. **Validar** se o colégio alterar a numeração.
2. **Análise de Negócios provisória.** A arquitetura H4E (A01–A04) é hipótese de redação, de uma minuta sem homologação coletiva final [16]; o guia a trata como complemento dispensável.
3. **Pendências da P3C com efeito no R3.** Das doze questões técnicas da P3C [16, §19], afetam este guia: P04-02 (indicador de sustentabilidade, granularidade, finalidade e retenção), P04-04 (mudanças e risco residual ao titular), P04-05 (encerramento com GO09), P04-06 (aquisições e recursos) e P04-12 (verificações jurídicas de P+). O guia as registra como pontos de atenção, sem resolvê-las.
4. **Princípios.** A P3C relaciona os seis princípios aos quatro domínios por evidência textual, sem nota agregada; este guia usa os seis princípios do PMBOK 8, sem criar novos.
5. **Ordem dos processos de Privacidade.** PV05 (implementar controles e tratar incidentes) e PV06 (gerir transparência e direitos) trocaram de lugar em relação a P6 e P5 da P3A; o guia usa a ordem consolidada (§7.1).
6. **Conflito potencial de nomenclatura.** O código do componente aparece como RSRSR3-CC/DSRSR3-CC (P2) e SRSR3.SIPA-CC/DSRSR3.SIPA-CC (identificação do grupo); este relatório usa o primeiro par para os sistemas e o código de grupo apenas na identificação.

## 4. Critérios de adaptação sob medida para o R3

### 4.1 Variáveis do PMBOK 8 lidas para o R3

O *Guide* lista variáveis que influenciam a adaptação: criticidade, escala, duração, complexidade, padrões do setor, cultura, número de partes interessadas e maturidade em gestão de projetos [1, *Guide* §3.2]. A tabela as lê para o R3.

| Variável | Leitura típica no R3 | Efeito na gestão |
| --- | --- | --- |
| Criticidade | A avaliar por projeto: erros podem afetar renda, direitos dos titulares e segurança operacional; imagem e dados pessoais podem elevar a criticidade de DSQ2 | Controles proporcionais aos impactos verificados, inclusive em privacidade, inclusão e segurança |
| Escala | Pequena por cooperativa; grande na rede | Projetos pequenos, plano enxuto; rede exige integração |
| Duração | Incrementos curtos por DSQ; programa longo | Ciclos repetidos; gates por configuração |
| Complexidade | Sociotécnica, com muitas interfaces | Mapa de interfaces e acordos de dados |
| Padrões do setor | PNRS, decretos, LGPD e, quando aplicável, mecanismos de certificação | Verificar requisitos de prestação de contas e proteção de dados aplicáveis ao projeto |
| Cultura | Autogestão, assembleia, saber tácito | Governança participativa; comunicação simples |
| Partes interessadas | Muitas e heterogêneas (catadores, SLU, compradores, moradores) | Engajamento diferenciado, incluindo titulares passivos |
| Maturidade | Baixa a média em gestão de projetos e em dados | Modelos prontos, treinamento, apoio da universidade |

### 4.2 Ciclo de vida e abordagem

**Escolha** [ADAPT]: abordagem **híbrida** por configuração. Dentro de cada DSQ, planejamento preditivo para o que é regulado ou de alto custo de erro (inventário de dados, RIPD, requisitos legais, cronograma de marcos), e entrega adaptativa e incremental para o que depende de aprendizado de campo (calibração, interface, treinamento). Cada DSQ é um **incremento** com os cinco focos. O PMBOK 8 apresenta a combinação preditiva/adaptativa como abordagem híbrida e aceita sua escolha por critérios do produto, da equipe e da cultura [1, *Standard* cap. 4; *Guide* §3.4]. Esta escolha cumpre o passo 1 do processo de adaptação (Tabela 1a).

**Hierarquia de gestão** [R3, P2B]: a escala do dia e a alocação na esteira são **operações**; a implantação de cada DSQ é **projeto**; a rede de cooperativas e os contratos são o **programa** P3RD; a prioridade de investimento é o **portfólio** AEDR. O guia regula o nível *projeto* e declara suas interfaces com os outros três.

### 4.3 Matriz central: característica do R3 → adaptação → prática → responsável → evidência

Esta é a matriz que mostra o que é "sob medida". A coluna *Operação* usa as cinco do *Guide*: **A**dicionar, **M**odificar, **R**emover, **C**ombinar, **L**inhar (alinhar). Responsáveis são papéis, não pessoas; a atribuição real cabe ao projeto.

**Tabela 4 — Matriz de adaptação do guia R3.**

| # | Característica do R3 | Escolha de adaptação | Prática (PMBOK 8 / SIPA) | Op. | Responsável | Evidência |
| ---: | --- | --- | --- | :-: | --- | --- |
| 1 | Autogestão: a assembleia decide; os dados são da cooperativa [R3] | Autoridade de decisão local; comitê enxuto com representação da cooperativa | *Initiate Project or Phase*; *Assess and Implement Changes* [PMI] | M | Coordenação da cooperativa; gerente do projeto | Ata ou termo; registro de decisões |
| 2 | Inclusão produtiva é filtro de projeto [R3] | Critério de exclusão no escopo: sem vigilância nem substituição de catadores | *Elicit and Analyze Requirements*; *Define Scope* [PMI]; 5SPA e 4BAL | A | Gerente do projeto; representantes de catadores | Requisitos; critérios de aceitação; lista de exclusões |
| 3 | Dados pessoais de cooperados, imagens, moradores [R3] | Processos PV01–PV08 com gates antes de iniciar novo tratamento de dados pessoais | PV01–PV08 [P3C]; *Identify Stakeholders*; *Identify Risks* [PMI] | A | Encarregado de dados; gerente do projeto | Inventário; RIPD; registro de decisões |
| 4 | Baixa maturidade digital; conectividade e energia limitadas [R3] | Incrementos simples; operação desconectada; treinamento embutido | *Plan Communications Management*; *Lead the Team* [PMI] | M | Gerente do projeto; equipe técnica | Plano de comunicação; teste offline; registro de treinamento |
| 5 | Recursos financeiros restritos; renda variável [R3] | Orçamento por configuração com reserva; custo de privacidade explícito | *Estimate Costs*; *Develop Budget*; *Monitor and Control Finances* [PMI]; I03 [P3C] | M | Gerente do projeto; tesouraria da cooperativa | Orçamento por DSQ; reserva; variações |
| 6 | Rede multiorganizacional [R3] | Acordos de dados e de papéis; processos harmonizados | *Plan Sourcing Strategy*; *Manage Communications* [PMI] | L | Gerente do projeto; SLU; cooperativas | Acordos; matriz de responsabilidades |
| 7 | Evolução por cadeia DSQ(k) [R3] | Marcos = critérios de avanço de DSQ; validação por configuração | *Develop Schedule*; *Validate Scope* [PMI]; SU04 [P3C] | M | Gerente do projeto; coordenação | Cronograma de marcos; ata de validação |
| 8 | Agentes de IA recomendam, não decidem [R3] | Regra de decisão humana; log de recomendações aprovadas | *Manage Project Execution*; *Assess and Implement Changes* [PMI] | A | Coordenação ou assembleia | Trilha de auditoria; registro de aprovação |
| 9 | Prestação de contas e, quando aplicável, certificação de massa [R3] | Requisito de conciliação de pesagem; verificação de qualidade | *Manage Quality Assurance* [PMI]; 3QPD | A | Responsável de qualidade; gerente do projeto | Conciliação; relatório de qualidade |
| 10 | Retorno R3 → DM e destino de suportes em D [R3] | Limites de compartilhamento e destino de dados acordados | *Integrate and Align Project Plans* [PMI]; PV02 e PV08 [P3C] | L | Gerente do projeto; encarregado | Acordo de dados; registro de destino |
| 11 | Gêmeo do sistema e gêmeo do projeto [R3] | Dados do sistema alimentam o registro de riscos do projeto | *Monitor Risks*; *Monitor and Control Project Performance* [PMI] | C | Gerente do projeto | Registro de riscos com gatilhos medidos |
| 12 | Saber tácito e rotatividade [R3] | Captura de conhecimento por incremento; lições por DSQ | *Manage Project Knowledge* [PMI] | M | Equipe; coordenação | Registro de lições; ontologia de materiais |
| 13 | Propósito socioambiental: desvio de aterro, renda [R3] | Indicadores de sustentabilidade nos critérios de aceitação | SU03 e SU04 [P3C]; 5SPA [PMI] | A | Gerente do projeto; coordenação | Indicadores com linha de base ou plano de obtenção |
| 14 | Maturidade tecnológica desigual entre DSQ [R3] | Nível de prontidão e tipo de atividade (P&D, protótipo, implantação) por configuração | I02 e I03 [P3C]; *Estimate Resources* [PMI] | A | Equipe técnica; universidade | Ficha de prontidão por DSQ |
| 15 | Decisões sob incerteza e recursos limitados [R3] | Gate "vale iniciar / avançar?" com critério de risco explícito | A01 e A02 [P3C]; *Initiate Project or Phase*; *Plan Risk Management* [PMI] | A | Coordenação; gerente do projeto | Registro do gate; critério e decisão |
| 16 | Nem todo projeto compra de terceiros [R3] | Retirar a etapa de seleção de fornecedor quando não houver aquisição; se houver, formalizar conforme as regras aplicáveis, inclusive cláusulas de dados | *Plan Sourcing Strategy* [PMI] | R | Gerente do projeto | Justificativa de não aplicação ou instrumento de aquisição |
| 17 | Projeto pequeno [R3] | Planos de escopo e de cronograma reunidos, com rastreabilidade | *Plan Scope Management*; *Plan Schedule Management* [PMI] | C | Gerente do projeto | Plano integrado enxuto |

As 17 linhas cobrem as cinco operações: adicionar (2, 3, 8, 9, 13, 14, 15), modificar (1, 4, 5, 7, 12), remover (16), combinar (11, 17) e alinhar (6, 10). Nenhuma operação dispensa exigência legal ou contratual [1, *Guide* §3.3]. Aplicado o teste de não redundância (§3.2), as linhas 13 a 15 acrescentam **critérios e gates** a processos nativos, não processos novos.

## 5. O guia: dez decisões de gestão ao longo do projeto R3

Cada decisão é uma **ficha**: objetivo, quando se aplica, responsável, entradas, ações, saídas e evidências, critério de decisão e motivo da adaptação. As fichas seguem a ordem do projeto e podem ser repetidas a cada configuração DSQ. Não são processos novos do PMBOK 8: agrupam processos oficiais [PMI] e, onde indicado, processos propostos [P3C]. Entradas e saídas são exemplos para adaptação, não exigências.

**Figura 2 — As dez decisões e os cinco focos, com os gates.** Os três gates (G1, G2, G3) são pontos de decisão do guia; a seta tracejada indica o retorno ao planejamento quando uma mudança relevante ocorre. *Elaboração própria.*

<!-- Diagrama: cinco blocos IN, PL, EX, MC, CL. IN: D1, D2. PL: D3–D7. EX: D8. MC: D9. CL: D10. Portões G1 (vale iniciar), G2 (novo tratamento de dados pessoais ou câmera) e G3 (avançar de DSQ). Seta tracejada de MC para PL: "mudança relevante". Texto alternativo: dez decisões distribuídas em cinco áreas de foco, com três gates. -->

```mermaid
flowchart LR
    IN["IN · D1 delimitar e decidir<br/>D2 partes interessadas e titulares"] --> G1{{"G1 vale iniciar?"}}
    G1 --> PL["PL · D3 escopo · D4 privacidade e impacto<br/>D5 prazo, custo, recursos<br/>D6 riscos · D7 comunicação"]
    PL --> G2{{"G2 dados pessoais / câmera?"}}
    G2 --> EX["EX · D8 executar, qualidade, direitos"]
    EX --> MC["MC · D9 monitorar, mudar, avançar"]
    MC --> G3{{"G3 avançar de DSQ?"}}
    G3 --> CL["CL · D10 transitar e encerrar"]
    MC -. mudança relevante .-> PL
```

### D1 — Delimitar o projeto e decidir se vale iniciar (G1)

| Campo | Conteúdo |
| --- | --- |
| **Objetivo** | Definir qual incremento do gêmeo (qual DSQ, em que cooperativa) será tratado e decidir, com critério explícito, se vale iniciar. |
| **Quando** | Antes de qualquer planejamento detalhado; repetir a cada novo DSQ ou projeto. |
| **Responsável** | Coordenação ou assembleia da cooperativa (decide); gerente do projeto (prepara); universidade (apoio técnico). |
| **Entradas** | Necessidade e lacuna observadas; descrição FSPC do componente (Tabela 2); restrições legais; recursos disponíveis (ou ausência). |
| **Ações** | Escolher uma DSQ como fronteira; levantar alternativas; estimar esforço e riscos em ordem de grandeza; avaliar prontidão tecnológica; declarar hipóteses onde não houver patrocinador, orçamento ou autorização. |
| **Saídas / evidências** | Registro do gate G1 (decisão, critério, data, decisores); lista de hipóteses; delimitação do projeto. |
| **Critério de decisão** | A necessidade é verificável? Há alternativa mais simples? O risco a pessoas (dados, renda) é aceitável com os controles previstos? Há responsável para sustentar os benefícios? Se qualquer resposta for "não sei", iniciar só um incremento de aprendizado. |
| **Motivo da adaptação** | Cooperativas têm pouca folga financeira e decidem em assembleia; o gate fundamenta um termo de abertura enxuto e traz a análise de negócios ajustada a risco (A01 e I01 [P3C], dispensáveis se o *business case* e o termo de abertura já bastarem). **Operação:** modificar *Initiate Project or Phase* (linha 1) e adicionar o gate (linha 15). |

### D2 — Identificar partes interessadas e titulares de dados

| Campo | Conteúdo |
| --- | --- |
| **Objetivo** | Saber quem é afetado e quais dados pessoais serão tratados, inclusive quem não participa do projeto. |
| **Quando** | Na iniciação; revisar quando mudar a finalidade, a tecnologia ou o compartilhamento. |
| **Responsável** | Gerente do projeto; encarregado de dados; representantes de catadores. |
| **Entradas** | Atores e fronteiras (§2.3); fluxos da Figura 1; inventário preliminar de dados (P2B). |
| **Ações** | Executar *Identify Stakeholders* com a categoria "titular de dados pessoais"; executar PV01 (inventário por dado, finalidade, direção e frequência do fluxo: modelo, sombra ou gêmeo) [P3C]; marcar quem está fora do projeto (moradores do DM). |
| **Saídas / evidências** | Registro de partes interessadas com titulares; inventário inicial de dados e fluxos; mapa de interfaces. |
| **Critério de decisão** | Cada dado tem finalidade, titular e destino identificados? O que não for necessário à função não entra. |
| **Motivo da adaptação** | O R3 trata dado de cooperado, imagem e, por retorno de rota, informação ligada a domicílios; a distinção entre parte interessada e titular é essencial [P3C]. **Operação:** adicionar PV01 e alterar *Identify Stakeholders* (linha 3). |

### D3 — Definir escopo e requisitos com filtro de inclusão

| Campo | Conteúdo |
| --- | --- |
| **Objetivo** | Fixar o que o incremento entrega e o que não fará, com a inclusão produtiva como filtro. |
| **Quando** | Planejamento, antes de orçar. |
| **Responsável** | Gerente do projeto; catadores e coordenação; equipe técnica. |
| **Entradas** | Delimitação (D1); partes interessadas (D2); critérios de sustentabilidade. |
| **Ações** | *Elicit and Analyze Requirements* com cooperados no galpão; *Define Scope* com lista explícita de exclusões (sem ranking individual, sem monitoramento individual de trabalhador, sem automação total); requisito de conciliação de pesagem; indicadores socioambientais (desvio de aterro, renda) com linha de base ou plano para obtê-la. |
| **Saídas / evidências** | Requisitos priorizados; enunciado de escopo com exclusões; critérios de aceitação; requisitos de rastreabilidade. |
| **Critério de decisão** | O requisito é necessário para a função? Preserva o catador como decisor? É verificável? |
| **Motivo da adaptação** | O R3 elimina a vigilância individual (o artigo de referência previa luvas e câmera por trabalhador; o grupo redesenhou para métricas por posto) [2, 3]. **Operação:** adicionar exclusões (linha 2), indicadores (linha 13) e requisito de qualidade (linha 9). **P3C:** SU03 e SU04 integram indicador e linha de base ao escopo e ao cronograma, sem duplicar a estrutura analítica do projeto. |

### D4 — Planejar privacidade e avaliar impacto (G2)

| Campo | Conteúdo |
| --- | --- |
| **Objetivo** | Decidir finalidade, hipótese de base legal, papéis, retenção e controles **antes** de iniciar novo tratamento de dados pessoais ou instrumentar. |
| **Quando** | Antes de iniciar o tratamento previsto para a DSQ, instalar câmera ou integrar dados pessoais com outro gêmeo; a decisão é registrada em G2. |
| **Responsável** | Encarregado de dados e coordenação (decidem); gerente do projeto (integra); assessoria jurídica (apoio). |
| **Entradas** | Inventário (D2); arquitetura do gêmeo; mapa de fluxos. |
| **Ações** | PV02 planejar a gestão da privacidade; PV03 avaliar ameaças e impactos (aplicar o LINDDUN ao fluxo de dados, decidir se cabe RIPD, conforme orientação da ANPD [10], e registrar a decisão); PV04 planejar requisitos e controles proporcionais, com teste de aceitação: agregação por posto, processamento local, descarte após extração de métricas, restrição de acesso, retenção. |
| **Saídas / evidências** | Plano de privacidade; registro de avaliação de impacto e, quando cabível, RIPD; plano de controles com responsáveis; registro do gate G2. |
| **Critério de decisão** | Sem inventário, finalidade, base legal validada e decisão sobre RIPD, não se inicia tratamento de dados pessoais nem instrumentação. Este guia exige RIPD antes da DSQ2 com câmera como condição de projeto [3]; a exigência legal de RIPD depende do caso concreto [10]. |
| **Motivo da adaptação** | Imagens da esteira e dados de produção por posto podem reidentificar pessoas ou virar instrumento de pressão. **Operação:** adicionar PV02–PV04 como gate (linha 3). |

### D5 — Planejar prazo, custos e recursos por configuração

| Campo | Conteúdo |
| --- | --- |
| **Objetivo** | Montar cronograma de marcos, orçamento e recursos por DSQ, de modo que cada avanço tenha critério e custo previsto. |
| **Quando** | Planejamento; revisar a cada mudança. |
| **Responsável** | Gerente do projeto; tesouraria da cooperativa; universidade. |
| **Entradas** | Escopo (D3); controles (D4); critérios de avanço da DSQ. |
| **Ações** | *Develop Schedule* com marcos = critérios de avanço (registros completos, calibração com erro aceito, acordo de rede); *Estimate Costs* e *Develop Budget* por DSQ, com reserva e linha de custo de privacidade (RIPD, treinamento, atendimento a titulares); *Estimate Resources* com ficha de prontidão tecnológica; combinar planos de escopo e cronograma quando o projeto for pequeno. |
| **Saídas / evidências** | Cronograma de marcos; orçamento por DSQ com reserva; plano de recursos; ficha de prontidão. |
| **Critério de decisão** | O orçamento cobre o ciclo completo dos dados (inclusive descarte)? O recurso técnico estará disponível após a transição? |
| **Motivo da adaptação** | A renda da cooperativa varia; custos escondidos de privacidade e manutenção inviabilizam a continuidade [P3C; origem P3A]. **Operação:** modificar *Estimate Costs*/*Develop Budget* (linha 5), modificar *Develop Schedule* (linha 7), combinar planos (linha 17), adicionar prontidão (linha 14). **P3C:** I03 liga fundos e capacidades ao estágio de prontidão; compras seguem o fluxo F04-02 (Tabela 5a). |

### D6 — Planejar riscos e respostas

| Campo | Conteúdo |
| --- | --- |
| **Objetivo** | Tratar riscos ao projeto e riscos às pessoas no mesmo registro, com gatilhos medidos pelo gêmeo. |
| **Quando** | Planejamento; revisar em cada G e a cada mudança. |
| **Responsável** | Gerente do projeto; encarregado de dados; coordenação. |
| **Entradas** | Inventário; avaliação de impacto; histórico de operação do gêmeo do sistema. |
| **Ações** | *Plan Risk Management* com escala de impacto que inclua dano ao titular e rendimento do catador; *Identify Risks* com categorias de privacidade (causa, evento, consequência para a pessoa); *Perform Risk Analysis*; *Plan Risk Responses* (incluindo aceitação de risco residual com responsável nomeado); ligar o registro de riscos do projeto aos indicadores do gêmeo do sistema. |
| **Saídas / evidências** | Registro de riscos com gatilhos; escala de impacto; respostas e responsáveis. |
| **Critério de decisão** | Risco residual alto à pessoa exige decisão registrada da coordenação ou assembleia. |
| **Motivo da adaptação** | Risco ao projeto não esgota risco à pessoa [P3C]; o gêmeo do sistema produz dados que alimentam o risco do projeto (P2B). **Operação:** modificar (inclusões da Tabela 8) e combinar (linha 11). |

### D7 — Planejar comunicações e engajamento

| Campo | Conteúdo |
| --- | --- |
| **Objetivo** | Garantir que cooperados, SLU, compradores e titulares entendam o que é registrado, para quê e como reclamar. |
| **Quando** | Planejamento; reforçar antes de G2 e de cada DSQ. |
| **Responsável** | Gerente do projeto; coordenação; encarregado. |
| **Entradas** | Partes interessadas e titulares; plano de privacidade; limitações de conectividade e de escolaridade digital. |
| **Ações** | *Plan Stakeholder Engagement* e *Plan Communications Management* com canais simples (assembleia, painel visível no galpão, mensagem curta), linguagem acessível, informação sobre finalidade e canal de direitos; acordo de comunicação com SLU e compradores. |
| **Saídas / evidências** | Plano de engajamento e de comunicações enxuto; painel de transparência ao cooperado; acordos de dados. |
| **Critério de decisão** | O cooperado consegue explicar o que o gêmeo registra sobre ele? Se não, rever. |
| **Motivo da adaptação** | A cultura é de assembleia; a conectividade é limitada; titulares passivos existem fora do projeto. **Operação:** modificar (linha 4) e alinhar (linha 6). |

### D8 — Executar, garantir qualidade e atender direitos

| Campo | Conteúdo |
| --- | --- |
| **Objetivo** | Executar o incremento com qualidade verificável, controles de privacidade ativos e decisão humana sobre as recomendações dos agentes. |
| **Quando** | Execução da DSQ em curso. |
| **Responsável** | Gerente do projeto; equipe técnica; coordenação; encarregado. |
| **Entradas** | Planos (D3–D7); controles aprovados; canais para titulares. |
| **Ações** | *Manage Project Execution* e *Manage Quality Assurance* (conciliar pesagem, validar divergências por pessoa); *Manage Stakeholder Engagement* e *Manage Communications* (registrar manifestações de titulares); PV05 implementar controles e tratar incidentes (diferenciar evento de privacidade e incidente de segurança); PV06 gerir transparência e direitos dos titulares [P3C]; registrar toda recomendação de agente e a decisão humana associada; *Lead the Team* (treinamento no posto). |
| **Saídas / evidências** | Relatório de qualidade; trilha de auditoria; registros de pedidos de titulares; evidência de controles; registro de treinamento. |
| **Critério de decisão** | Divergência de pesagem sem validação humana não é consolidada; recomendação sem aprovação não vira ordem. |
| **Motivo da adaptação** | Os agentes recomendam e a cooperativa decide [R3]; a qualidade depende da rastreabilidade da massa. **Operação:** adicionar regra de decisão humana (linha 8) e qualidade (linha 9). |

### D9 — Monitorar, mudar e decidir avançar de DSQ (G3)

| Campo | Conteúdo |
| --- | --- |
| **Objetivo** | Verificar se o incremento atingiu seus critérios e decidir se avança, repete ou para. |
| **Quando** | Em cada marco e ao fim de cada DSQ. |
| **Responsável** | Coordenação ou assembleia (decide); gerente do projeto; encarregado. |
| **Entradas** | Relatórios de desempenho; indicadores do gêmeo; mudanças solicitadas; registros de privacidade. |
| **Ações** | *Monitor and Control Project Performance*; *Validate Scope* com os critérios de aceitação; *Monitor Risks* com gatilhos de privacidade; *Assess and Implement Changes* (nova finalidade, novo dado, novo fornecedor voltam a D4); PV07 revisar eficácia dos controles, incluindo efeito sobre pessoas; indicadores de efetividade do canal de titulares. |
| **Saídas / evidências** | Registro do gate G3; solicitações de mudança decididas; atualização de planos; relatório de desempenho. |
| **Critério de decisão** | Avançar se (i) critérios de avanço da DSQ atendidos, (ii) risco residual aceito com responsável, (iii) nenhuma nova finalidade sem avaliação. |
| **Motivo da adaptação** | O gêmeo evolui em cadeia; cada passo precisa de prova de prontidão. **Operação:** modificar *Validate Scope* e *Assess and Implement Changes* (linhas 1, 7, 8). **P3C:** I04 recomenda e A03 examina a mudança material de premissas; decide a coordenação ou a assembleia, conforme F04-01 e F04-04 (Tabela 5a). |

### D10 — Transitar e encerrar

| Campo | Conteúdo |
| --- | --- |
| **Objetivo** | Passar o incremento à operação da cooperativa, decidir o destino dos dados e registrar o aprendizado. |
| **Quando** | Fim de cada DSQ e do projeto. |
| **Responsável** | Gerente do projeto; coordenação; encarregado; equipe. |
| **Entradas** | Resultados e validações; inventário atualizado; requisitos de retenção. |
| **Ações** | *Close Project or Phase*; PV08 decidir conservação, transferência ou eliminação de cada conjunto de dados e dos suportes físicos (combinado com o aterro, D); transferir operação e manutenção a responsável da cooperativa; *Manage Project Knowledge* (lições, ontologia de materiais); relatório final no formato do PMBOK 6, item 4.7.3.3 (ver §11). |
| **Saídas / evidências** | Registro de destino dos dados e responsabilidades futuras; termo de transição; lições aprendidas; relatório final. |
| **Critério de decisão** | Encerrar apenas com responsável de operação nomeado e destino de dados decidido. |
| **Motivo da adaptação** | Encerrar o projeto não encerra o tratamento de dados; o gêmeo continua na operação. **Operação:** adicionar PV08 (linha 10) e modificar captura de conhecimento (linha 12). **P3C:** o encerramento combina SU07, I04, PV08 e A04 sob a decisão de GO09 (F04-05, Tabela 5a). |

## 6. SIPA no contexto R3

A Tabela 5 mostra como cada domínio SIPA influencia decisões do projeto, com os processos da P3C [16] efetivamente usados. Privacidade tem os oito processos PV01–PV08, apoiados no NIST Privacy Framework [11]; S, I e A entram pelos processos candidatos selecionados na Tabela 3, sob o teste de não redundância. Exemplos referem-se ao galpão e ao gêmeo, **sem alegar implementação real**.

**Tabela 5 — Contribuição de S, I, P e A às decisões do guia.**

| Domínio SIPA | Concentração (P3C) e processos usados | Decisões influenciadas | Exemplo no galpão/cooperativa | Exemplo no gêmeo digital | Evidência | Condição |
| --- | --- | --- | --- | --- | --- | --- |
| **S** Sustentabilidade | Nascimento (BI): SU03, SU04, SU06, SU07 | D3, D5, D9, D10 | Indicador de desvio de aterro e de renda por cooperado entra no critério de aceitação | Painel com massa desviada por material, conciliada com pesagem | Indicador com linha de base ou plano de obtenção | [P3C] + 5SPA [PMI] |
| **I** Inovação | Meios (ME): I01–I04 | D1, D5, D9 | Decidir se o passo é P&D, protótipo ou implantação; não orçar piloto como produção | Ficha de prontidão por DSQ; DSQ2 (câmera) com prontidão menor que DSQ1 (registro); I04 recomenda o avanço e a coordenação decide | Ficha de prontidão; tipo de atividade | [P3C] |
| **P** Privacidade | Quem (WH): PV01–PV08 | D2, D4, D6, D7, D8, D10 | Painel que o cooperado vê; sem ranking individual | RIPD antes da câmera; imagens processadas no local | Inventário; RIPD; registro de destino | [P3C] |
| **A** Análise de negócios com decisões ajustadas a riscos | Consolidação (CO): A01–A04 (H4E provisória) | D1, D6, D9, D10 | Assembleia decide com critério explícito de risco e benefício | Gates G1–G3 com registro de critério e decisão; A01–A04 dispensáveis se os registros nativos bastam | Registro de gates | [P3C] |

**Como se influenciam.** Sustentabilidade e privacidade podem competir: monitorar mais aumenta a rastreabilidade (certificados de crédito) mas também a identificação. O guia resolve pelo critério de **necessidade** (D3, D4): coletar o mínimo para comprovar a massa e proteger o catador. Na P3C, essa tensão é a interface SP02 (indicador *versus* minimização de dados) [16, §13]. Inovação e análise de negócios competem por recursos: o gate G1 evita iniciar um piloto sem responsável para sustentá-lo.

**Tabela 5a — Fluxos de coerência da P3C aplicados às decisões do R3.**

| Fluxo da P3C [16, §14] | Sequência proposta | Onde acontece no R3 | Ficha e gate | Quem decide |
| --- | --- | --- | --- | --- |
| F04-01 Portão de inovação | I03 → I04 → restrições de S e P → A03 (se material) → GO07/GO08 | Passagem da DSQ1 para a DSQ2 | D9, G3 | Coordenação ou assembleia; I e A recomendam |
| F04-02 Aquisição e contrato | SU04 + I03 + PV04 + A02 (se necessário) → GO03/RE03 | Compra de câmera, balança ou serviço em nuvem, com cláusulas de dados | D5, D4 | Coordenação; gerente do projeto |
| F04-03 Publicação de indicador | SU03 → SU06 + PV04/PV07 → comunicação (ST) | Painel ao cooperado e relatório à SLU e a compradores, sem granularidade por pessoa | D7, D8 | Coordenação; encarregado de dados |
| F04-04 Mudança de sensor ou de modelo de IA | I01/I02 → PV01/PV07 → A03 (se material) → GO08 | Novo sensor ou agente A3 que passa a cruzar dados antes separados | D9, com retorno a D4 | Coordenação ou assembleia |
| F04-05 Encerramento e transição | SU07 + I04 + PV08 + A04 → GO09 | Transição da DSQ à operação da cooperativa; destino dos dados e dos suportes | D10 | Coordenação |

Vale a regra da P3C: I e A recomendam, a Governança decide; se o processo nativo basta, nenhuma saída SIPA nova é exigida.

## 7. Privacidade aplicada ao R3: PV01–PV08, gates e inclusões

### 7.1 Os oito processos aplicados

**Tabela 6 — Processos PV01–PV08 [P3C] aplicados ao R3.** Entre parênteses, o código global provisório da P3C [16, §9.4]; a coluna "Na P3A" mostra a numeração anterior do grupo. As colunas de decisão e de exemplo são ilustrativas.

| Processo da P3C | Na P3A | Decisão | No R3 | Ficha |
| --- | :-: | --- | --- | --- |
| PV01 (IN06) Identificar titulares, dados pessoais e fluxos | P1 | Quais dados e de quem | Cadastro de cooperados; produção por posto; imagens; endereços do DM; direção do fluxo (retorno por rota é fluxo de gêmeo) | D2 |
| PV02 (PL26) Planejar a gestão da privacidade | P2 | Finalidade, base legal a verificar, papéis, retenção | Papéis entre cooperativa, SLU, universidade e outros gêmeos; dados pertencem à cooperativa | D4 |
| PV03 (PL27) Avaliar ameaças e impactos à privacidade | P3 | Cabe RIPD? Que ameaças e riscos às pessoas? | RIPD antes de DSQ2; risco de inferir comportamento e de ranquear pessoas | D4 |
| PV04 (PL28) Planejar requisitos e controles de privacidade | P4 | Quais requisitos, controles proporcionais e testes de aceitação | Agregação por posto; processamento local; descarte após métricas; acesso restrito | D4 |
| PV05 (EX10) Implementar controles e tratar incidentes | **P6** | Controles ativos e resposta | Evidência de processamento local; registro de incidentes | D8 |
| PV06 (EX11) Gerir transparência e direitos dos titulares | **P5** | Como informar e atender titulares | Painel ao cooperado; canal para pedidos; encaminhamento ao controlador | D7, D8 |
| PV07 (MC14) Monitorar riscos, conformidade e práticas | P7 | Eficácia e novas finalidades | Gatilho: agente que passa a cruzar dados antes separados | D9 |
| PV08 (CL04) Encerrar ou transferir o tratamento de dados pessoais | P8 | Destino dos dados e suportes | Decisão de conservação, eliminação ou anonimização; combinação com o aterro | D10 |

**Mudança de ordem.** Na P3A do grupo, P5 era gerir comunicação e direitos e P6 implementar controles; na consolidação [15, 16] a ordem passou a PV05 implementar controles e tratar incidentes e PV06 gerir transparência e direitos. O antigo P4 (planejar respostas e controles) tornou-se PV04 (requisitos e controles), com a matriz ameaça → requisito → controle → teste; as demais posições são mantidas. As fichas D4, D8 e D10 usam a ordem consolidada.

### 7.2 Inventário e gates de dados do R3

**Tabela 7 — Dados do R3, hipóteses de base legal e gate.** Bases legais são **hipóteses a validar com o encarregado de dados** [3]. A LGPD é a lei brasileira de proteção de dados pessoais [7].

| Dado | Finalidade | Base legal possível (LGPD) | Controle mínimo | Gate |
| --- | --- | --- | --- | --- |
| Cadastro de cooperados | Gestão, rateio, contratos | Execução de contrato (art. 7º, V); obrigação legal (art. 7º, II) | Acesso restrito; minimização | G2 |
| Produção por posto e turno | Planejamento e rateio | Execução de contrato; legítimo interesse (art. 7º, IX), com teste de balanceamento | Agregação; proibição de uso punitivo; transparência ao cooperado | G2 |
| Imagens da esteira | Composição do fluxo | Se pessoas forem identificáveis, hipótese do art. 7º a validar; legítimo interesse só para dados não sensíveis e após teste de balanceamento [14]. Se não houver pessoa identificável, não há dado pessoal nessa imagem | Enquadrar só a esteira; processar no local; descartar após extrair métricas | **RIPD antes de DSQ2: condição do guia** |
| Movimento ou postura identificáveis | Estudos de ergonomia | Hipótese do art. 7º a validar conforme finalidade e contexto; não presumir consentimento válido | Estudo voluntário; minimização; avaliação de impacto | G2 + decisão da assembleia |
| Biometria vinculada a pessoa | Estudos de ergonomia | Dado sensível: hipótese do art. 11 a validar; consentimento específico e destacado é uma possibilidade, se livre e adequado ao contexto | Evitar se não for necessária; controles reforçados; RIPD | RIPD + decisão da assembleia |
| Endereço de moradores | Agendamento de coleta | Tratado pelo gêmeo do DM | Compartilhamento mínimo entre gêmeos | Acordo de dados DM–R3 |

### 7.3 Inclusões e alterações nos processos de Partes Interessadas e Riscos, no R3

**Tabela 8 — Inclusões da P3B/P3C aplicadas ao R3.** A coluna "Uso no R3" mostra a decisão deste guia; as inclusões consolidadas estão em [15, §8].

| Processo existente [PMI] | Tipo | Uso no R3 |
| --- | --- | --- |
| *Identify Stakeholders* | Alteração e entrada | Registrar moradores e cooperados como titulares; usar inventário PV01 |
| *Plan Stakeholder Engagement* | Inclusão | Estratégia para titulares passivos (moradores): informação pelo DM |
| *Plan Communications Management* | Inclusão | Requisito de informar finalidade; restrição ao compartilhamento com SLU e compradores |
| *Manage Stakeholder Engagement* | Inclusão | Manifestações de cooperados e moradores tratadas como questões e encaminhadas a PV06 |
| *Manage Communications* | Alteração | Regras de acesso e retenção do painel e dos relatórios |
| *Monitor Stakeholder Engagement* | Inclusão | Indicador do canal de titulares |
| *Monitor Communications* | Inclusão | Verificar se o cooperado entende o painel |
| *Plan Risk Management* | Inclusão | Impacto inclui dano ao titular e à renda do catador |
| *Identify Risks* | Inclusão e entrada | Categorias de risco de privacidade (inferir comportamento, ranquear pessoas, reidentificar por rota e horário) |
| *Perform Risk Analysis* | Inclusão | Escala de impacto sobre titulares |
| *Plan Risk Responses* | Inclusão | Agregação, restrição, retenção; aceitação por responsável nomeado |
| *Implement Risk Responses* | Inclusão | Evidência de processamento local ligada ao risco |
| *Monitor Risks* | Inclusão | Gatilhos de nova finalidade, tecnologia ou fornecedor |

## 8. Demonstração: do sistema real às práticas, aos artefatos e às verificações

**Cenário hipotético.** A cooperativa **CH-1** (fictícia, no Distrito Federal) tem balança e registra apenas o peso total recebido por dia; a produtividade da triagem só aparece depois de vários dias de pesagem de fardos. Esse é o problema descrito para o R3: conhecer o agregado impede reagir à variabilidade do fluxo [3, 8]. A coordenação de CH-1 considera passar da DSQ1 (registro e visibilidade) à **DSQ2 (sombra instrumentada)**, com câmera sobre a esteira para estimar composição do fluxo. **Não há patrocinador, orçamento, medição nem autorização reais**; o cenário serve para percorrer o guia, não para afirmar implantação.

**Tabela 9 — Percurso do cenário pelo guia.**

| Etapa | Necessidade do sistema real | Linhas da matriz (Tabela 4) | Prática e ficha | Artefato produzido | Verificação |
| --- | --- | --- | --- | --- | --- |
| 1. Delimitar | Saber composição do fluxo na esteira para reagir no dia | 1, 15 | D1: decidir se vale iniciar a DSQ2; alternativa: amostragem manual por turno; A01 e I01 [P3C] só se o *business case* não bastar | Registro de G1 com alternativas, risco e hipóteses | O gate registra critério e decisores? Há alternativa mais simples comparada? |
| 2. Identificar | A câmera pode captar rostos e movimentos de cooperados | 3 | D2: PV01 inventaria imagens e dados de produção; classifica fluxo como sombra (sem retorno automático ao físico) | Inventário com titulares, finalidade, direção e frequência | Todo fluxo tem finalidade e titular? Nada coletado fora do inventário? |
| 3. Escopo | Catadores não podem virar alvo de vigilância | 2, 9 | D3: exclusões (sem ranking, sem monitoramento individual); conciliar composição com pesagem de fardos | Escopo com exclusões; critério de aceitação: composição estimada confrontada com pesagem | Alguma função exige identificar pessoa? Se sim, rever |
| 4. Privacidade (G2) | Imagem é dado de risco | 3, 10 | D4: PV02–PV04; decidir RIPD; controles: enquadrar só a esteira, processar no local, descartar após métricas | Plano de privacidade; RIPD; plano de controles | Existe RIPD antes de instalar a câmera? Controles têm responsável? |
| 5. Planejar | Recursos limitados; energia e conectividade fracas | 4, 5, 7, 14 | D5: marcos pelos critérios de avanço (registros completos; calibração aceita); orçamento por DSQ2 com reserva; prontidão da câmera menor que a do registro | Cronograma de marcos; orçamento; ficha de prontidão | O orçamento inclui RIPD, treinamento e descarte? |
| 6. Riscos | Reidentificação por posto e horário; pressão por produtividade | 11 | D6: riscos de privacidade no registro, com gatilhos medidos | Registro de riscos; escala com dano ao titular | Risco residual alto tem decisão da assembleia? |
| 7. Comunicação | Cooperados desconfiam do que a câmera faz | 4, 6 | D7: painel visível, explicação em assembleia, canal para dúvidas | Plano enxuto; painel de transparência | Um cooperado explica o que a câmera registra? |
| 8. Executar | Agente A3 recomenda alocação por posto | 8, 9 | D8: recomendação só vira ordem com aprovação; divergência de pesagem validada por pessoa | Trilha de auditoria; relatório de qualidade | Toda recomendação tem decisão humana registrada? |
| 9. Avançar (G3) | Decidir se a DSQ2 serve | 1, 7, 15 | D9: validar contra critérios; monitorar gatilhos; avaliar mudanças; I04 recomenda e a coordenação decide (F04-01) | Registro de G3; relatório de desempenho | Critérios atendidos? Houve nova finalidade sem avaliação? |
| 10. Encerrar | Dados e imagens não podem ficar sem dono | 10, 12 | D10: PV08 decide destino dos dados e suportes; lições; transição | Registro de destino; lições da DSQ2 | Há responsável pela operação? Destino de cada conjunto decidido? |

**O que o cenário mostra.** (i) A necessidade do real (conhecer o fluxo) não é abandonada pelo filtro de privacidade; ela é atendida de forma proporcional (métricas agregadas). (ii) Os gates fazem a gestão decidir *antes* de coletar. (iii) Cada artefato aponta para uma linha da Tabela 4, o que torna as escolhas rastreáveis.

**O que alimentará a entrega seguinte (marcos iniciais do projeto).** O cenário da DSQ2 expõe riscos e dependências que favorecem avaliar primeiro a **DSQ1 — registro e visibilidade** como projeto-candidato em uma cooperativa-piloto. A próxima entrega deverá comparar alternativas (processo manual, registro digital mínimo e câmera), explicitar necessidades e lacunas, benefícios mensuráveis, riscos iniciais (Tabela 9, etapas 2, 4 e 6), partes interessadas (§2.3) e as regras do guia que sustentarão o plano (fichas D1–D10). A escolha e autorização do projeto, do patrocinador e dos números dependem de validação; renda e desvio de aterro são benefícios futuros, sem atribuição direta à DSQ1.

## 9. Verificação, rastreabilidade e uso do guia

### 9.1 Lista de verificação de uso

Antes de aplicar o guia a um projeto R3, conferir:

1. A DSQ e a cooperativa estão delimitadas (D1)? Há registro do gate G1?
2. O inventário de dados existe, mesmo que conclua que não há dado pessoal (D2)?
3. O escopo declara exclusões e protege o catador como decisor (D3)?
4. Há base legal validada, decisão sobre RIPD e controles antes de iniciar novo tratamento de dados pessoais ou instrumentar (D4, G2)?
5. Cada marco tem critério de avanço e custo previsto (D5)?
6. O registro de riscos inclui dano a pessoas e gatilhos do gêmeo (D6)?
7. Cooperados e titulares conseguem saber o que é registrado (D7)?
8. Toda recomendação de agente tem decisão humana registrada (D8)?
9. Mudança de finalidade, dado ou fornecedor volta ao planejamento (D9)?
10. Dados e suportes têm destino e responsável após o encerramento (D10)?

### 9.2 Rastreabilidade das escolhas

Cada ficha cita as linhas da Tabela 4; cada linha da Tabela 4 cita a prática do PMBOK 8 ou do domínio proposto e o rótulo de condição. A tabela abaixo fecha o circuito inverso: de cada fonte para a decisão.

| Fonte | Elemento | Onde aparece no guia |
| --- | --- | --- |
| PMBOK 8 [1] | Processos de Governança (iniciar, integrar, executar, qualidade, mudanças, conhecimento, encerrar) | D1, D8, D9, D10 |
| PMBOK 8 [1] | Escopo (requisitos, definir, validar) | D3, D9 |
| PMBOK 8 [1] | Cronograma, Finanças, Recursos | D5 |
| PMBOK 8 [1] | Partes Interessadas, Riscos | D2, D6, D7, D9 |
| PMBOK 8 [1] | Adaptação (cap. 3 do *Guide*), com o processo de quatro passos | §4; Tabelas 1a e 4 |
| P3A/P3C [4, 16] | Quatro prescrições de elaboração da extensão PMBOK; F/S/P/C do guia; PISO como leitura de valor | Tabela 1b; §2.2 |
| P3C [16] | S+, I+, P+ e A+ (23 processos); interfaces; fluxos F04; teste de não redundância | §3.2; Tabelas 3, 5, 5a; D1, D3, D5, D9, D10 |
| P3B-P [15] (origem: P3A [4]) | PV01–PV08; inclusões nos 13 processos | D2, D4, D6–D10; Tabelas 6 e 8 |
| P2A/P2B [2, 3] | FSPC; DSQ; agentes; inventário; contexto legal | §2; Tabelas 2 e 7; linhas 1–17 |
| Material SIPA [6] | Contexto dos domínios S, I e A (Frascati, Oslo, *Guide to Business Analysis*, ISO 31000) | Tabela 5; linhas 13–15 |

### 9.3 Como o guia deve ser revisado

Revisar (i) quando a P3C for revista pelo colégio ou suas doze pendências forem resolvidas (Tabela 3 e §3.3); (ii) após o primeiro uso real em um projeto R3 (retrospectiva e diagnósticos do PMBOK 8 [1, *Guide* §3.6]); (iii) quando houver mudança normativa relevante (LGPD, decretos). Os diagnósticos do PMBOK 8 (entregas de baixa qualidade, aprovações demoradas, falta de transparência, partes interessadas pouco engajadas) servem de gatilho para reabrir uma linha da Tabela 4. Esta revisão é o passo 4 (melhoria contínua) da Tabela 1a.

## 10. Limites, validação e conclusão

**Limites.** (i) A P3C é proposta acadêmica, com arquitetura de Análise de Negócios provisória e pendências abertas (§3.3); Sustentabilidade, Inovação e Análise de Negócios foram aplicadas de forma seletiva e dispensável, e a Privacidade, na ordem consolidada. (ii) O guia é documental: não foi aplicado em cooperativa, e as bases legais e a necessidade de RIPD dependem de análise jurídica no caso concreto. (iii) As características do R3 vêm da P2A e da P2B, que usam literatura e protocolos do grupo e inventários preliminares; não foram verificadas em campo. (iv) A atribuição de responsáveis é por papel. (v) A tradução para o português de nomes de processos do PMBOK 8 é de trabalho.

**Validação recomendada.** Revisão por três perfis — gestão de projetos, proteção de dados e operação de cooperativas — com a lista de verificação da §9.1; teste do guia em dois projetos de DSQ com perfis diferentes (poucos dados pessoais; imagem na esteira); revisão da aplicação da P3C com representantes dos quatro domínios SIPA.

**Conclusão.** O PMBOK 8 oferece a estrutura de gestão, mas não diz como gerir um gêmeo digital de uma cooperativa de catadores. A contribuição deste guia é tornar explícita a adaptação: dezessete escolhas que ligam características do R3 a práticas, responsáveis e evidências; dez decisões de gestão com três gates; e a aplicação da consolidação GPH.SIPA: oito processos de privacidade (PV01–PV08) e complementos seletivos de sustentabilidade, inovação e análise de negócios. O resultado é uma estrutura de decisões a testar, não uma promessa de conformidade nem uma extensão oficial.

<!-- AVISO-IA:INICIO (subseção final; apagar tudo entre os marcadores a remove) -->
### 10.1 Uso de inteligência artificial

Este trabalho usou Claude Sonnet 5.5 (Claude Code) e OpenAI Codex (GPT-6) como apoio à elaboração e à revisão desta entrega. O grupo verificou o resultado e responde pelo conteúdo, conforme a Portaria CNPq nº 3.004/2026. A IA não é autora nem fonte.

CONSELHO NACIONAL DE DESENVOLVIMENTO CIENTÍFICO E TECNOLÓGICO (CNPq). *Portaria CNPq nº 3.004, de 16 de novembro de 2026*: institui diretrizes para o uso de modelos de Inteligência Artificial Generativa (IAG) e Inteligência Preditiva (IAP) na pesquisa científica apoiada pelo CNPq. Diário Oficial da União, Brasília, DF, seção 1, extra A, ed. 217-A, p. 1, 18 nov. 2026. Disponível em: <https://www.in.gov.br/web/dou/-/portaria-cnpq-n-3.004-de-16-de-novembro-de-2026-745254401>.
<!-- AVISO-IA:FIM -->

## 11. Relatório final do trabalho (formato PMBOK 6, item 4.7.3.3)

Este item segue o formato adaptado de Relatório Final do PMBOK 6, item 4.7.3.3 [17], o mesmo adotado na P3C [16], com as oito categorias na ordem do formato. Ele resume o desempenho do **trabalho acadêmico de elaboração do guia**, tomado como o projeto relatado, e **não** afirma que um projeto real de gêmeo digital foi executado ou encerrado. Em cada categoria, **fato** é o que consta dos documentos, **estimativa** é julgamento do grupo e **benefício futuro** é hipótese a testar.

| Categoria do formato | Tratamento neste relatório | Onde |
| --- | --- | --- |
| **1. Descrição resumida do projeto ou fase** | *Fato:* elaboração de um guia de gestão de projetos sob medida para gêmeos digitais do R3: delimitação do componente, aplicação da consolidação GPH.SIPA (P3C), critérios de adaptação em quatro passos, matriz de 17 escolhas, dez fichas de decisão com três gates, aplicação de SIPA e cenário demonstrativo. | §1 a §9 |
| **2. Objetivos de escopo, critérios e evidência de conclusão** | *Escopo:* guia reutilizável com práticas adotadas, ajustadas, combinadas ou acrescentadas, e justificadas. *Critério de conclusão:* seções 2 a 9 produzidas, com PV01–PV08, complementos de S+, I+ e A+ e fluxos F04. *Evidência (fato):* Tabelas 1a a 9 e fichas D1–D10. *Limite:* sem validação em campo. | §2 a §9 |
| **3. Objetivos de qualidade, verificação e variações** | *Objetivos:* rastreabilidade de cada escolha à fonte e rótulos de condição. *Fato:* rastreabilidade em §9.2 e Tabela 1. *Variações:* a primeira versão usou os processos P1–P8 da P3A, por falta da P3C, e o formato do PMBOK 8; esta versão adota PV01–PV08, a ordem consolidada e o formato do PMBOK 6. *Pendente:* a conferência final de nomes de processos, contagens e equivalência PT/EN pelos autores; sem revisão externa. | §1, §3.3, §9.2 |
| **4. Objetivos de custo e variações** | *Fato:* sem orçamento financeiro; esforço da equipe não medido. *Estimativa:* nenhuma. O retrabalho da revisão não foi quantificado. | — |
| **5. Validação do produto final** | *Fato:* síntese documental produzida e aplicada à P3C por leitura do seu relatório final em português. *Pendentes:* revisão cruzada entre os quatro integrantes; validação com representantes dos domínios SIPA; teste em projeto R3 (não realizado). | §9.3, §10 |
| **6. Cronograma e realização de benefícios** | *Fato:* elaborado em dezembro de 2026, com revisão após a P3C. *Benefício futuro:* decisões mais rápidas e rastreáveis são hipóteses; nenhum benefício foi medido. | §10 |
| **7. Necessidade que motivou o projeto** | A necessidade de um guia sob medida para gerir projetos de gêmeos digitais do R3 recebeu uma proposta estruturada; sua efetividade depende de validação. O guia alimenta a entrega seguinte (marcos iniciais do projeto), primeiro uso documental. | §1, §8 |
| **8. Riscos e questões encontrados e tratamento** | (i) P3C indisponível na primeira versão: base de trabalho com rótulos; depois aplicada. (ii) P1–P8 da P3A *versus* PV01–PV08: adotada a ordem consolidada (PV05 e PV06 trocados). (iii) Proposta do grupo apresentada como oficial: rótulos [PMI]/[P3C]/[ADAPT]. (iv) Dados do R3 vêm de documentos, não de campo: premissas (§2.5). (v) Tradução de termos do PMBOK 8: nomes oficiais em inglês preservados. (vi) Formato do relatório final do PMBOK 8 *versus* PMBOK 6, item 4.7.3.3: adotado este último, conforme orientação do professor. (vii) Erros de referência ou de número: conferência final proposta. | §1, §3.3, §7.1 |

## Referências

Numeradas na ordem de inclusão; [15] a [17] foram incluídas na revisão com a P3C. No texto, a numeração aparece entre colchetes, com a seção quando pertinente.

[1] PMI — PROJECT MANAGEMENT INSTITUTE. *The Standard for Project Management and A Guide to the Project Management Body of Knowledge (PMBOK Guide)*. 8. ed. Newtown Square: PMI, 2025. Documento de acesso restrito, obtido mediante aquisição ou associação ao PMI.

[2] GRUPO RECICLAGEM 1 / PRIVACIDADE 2. *Gestão do gêmeo digital de reciclagem em cooperativas sob a ótica da privacidade (SIPA)* (P2A). Brasília: PPCA/UnB, 2026. Entrega da disciplina GPTI.

[3] GRUPO RECICLAGEM 1 / PRIVACIDADE 2. *Consolidação dos gêmeos digitais do sistema de resíduos sólidos: Mobilizador Digital, Reciclagem e Aterro* (P2B). Brasília: PPCA/UnB, 2026. Entrega da disciplina GPTI.

[4] GRUPO PRIVACIDADE 2. *Privacidade como domínio de desempenho proposto para o PMBOK 8* (P3A). Brasília: PPCA/UnB, 2026. Entrega da disciplina GPTI.

[5] GRUPO PRIVACIDADE 2. *PMBOK 8: princípios, áreas de foco, domínios e adaptação sob medida* (P3D). Brasília: PPCA/UnB, 2026. Entrega da disciplina GPTI.

[6] SILVA, J. M.; ISHIKAWA, E. *Resumo das áreas de conhecimento SIPA: sustentabilidade, inovação e privacidade*. Brasília: PPCA/UnB, out. 2026. Material da disciplina.

[7] BRASIL. *Lei nº 13.709, de 14 de agosto de 2018*. Lei Geral de Proteção de Dados Pessoais (LGPD). Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm.

[8] GIEL, R.; DĄBROWSKA, A. Digital twin concept for manual waste sorting management. *Environment Protection Engineering*, v. 51, n. 1, p. 65-74, 2025. DOI: 10.37190/epe250104.

[9] BRASIL. *Decreto nº 10.936, de 12 de janeiro de 2022*; *Decreto nº 11.413, de 13 de fevereiro de 2023*; *Decreto nº 11.414, de 13 de fevereiro de 2023*. Brasília, DF. Textos oficiais disponíveis em: https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/d10936.htm; https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/decreto/d11413.htm; https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/decreto/d11414.htm.

[10] ANPD — AUTORIDADE NACIONAL DE PROTEÇÃO DE DADOS. *Relatório de Impacto à Proteção de Dados Pessoais (RIPD): perguntas e respostas*. Brasília: ANPD, [s.d.]. Disponível em: https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/relatorio-de-impacto-a-protecao-de-dados-pessoais-ripd.

[11] NIST — NATIONAL INSTITUTE OF STANDARDS AND TECHNOLOGY. *NIST Privacy Framework: a tool for improving privacy through enterprise risk management*. Versão 1.0. Gaithersburg: NIST, 2020. Disponível em: https://www.nist.gov/privacy-framework.

[12] GHARAJEDAGHI, J. *Systems thinking: managing chaos and complexity*. 3. ed. Burlington: Morgan Kaufmann, 2011.

[13] DIGITAL TWIN CONSORTIUM (DTC). *Digital twins capabilities periodic table*. Versão 1.2. [S.l.]: DTC, 2025.

[14] ANPD — AUTORIDADE NACIONAL DE PROTEÇÃO DE DADOS. *Guia orientativo: hipóteses legais de tratamento de dados pessoais — legítimo interesse*. Brasília: ANPD, 2024. Disponível em: https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_orientativo_hipoteses_legais_tratamento_de_dados_pessoais_legitimo_interesse.

[15] COLÉGIO PARCIAL DE PRIVACIDADE (GRUPOS DS1, R31 E DM1). *GPH.SIPA.P+: o domínio Privacidade consolidado no PMBOK 8* (P3B). Brasília: PPCA/UnB, nov. 2026. Entrega da disciplina GPTI.

[16] COORDENAÇÃO DA CONSOLIDAÇÃO P3C (SADAO MIZUNO, L., coord. geral). *GPH.SIPA: consolidação técnico-científica dos quatro domínios SIPA: relatório final em português* (P3C). Brasília: PPCA/UnB, 25 nov. 2026. Entrega da disciplina GPTI.

[17] PMI — PROJECT MANAGEMENT INSTITUTE. *A Guide to the Project Management Body of Knowledge (PMBOK Guide)*. 6. ed. Newtown Square: PMI, 2017. Item 4.7.3.3, *Final report*, adotado como formato do relatório final por orientação da disciplina.
