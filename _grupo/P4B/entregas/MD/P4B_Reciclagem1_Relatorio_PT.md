# Marcos iniciais do projeto de gêmeo digital da Reciclagem 1: necessidades, *business case*, benefícios, termo de abertura e plano de gestão

**Grupo SIPA:** Privacidade 2 · **Componente:** Reciclagem 1 (R3) via cooperativas de catadores (RSRSR3-CC / DSRSR3-CC) · **Código:** 3p2 / 3R31  
**Integrantes:** Filipe Alves de Sousa, Emanuel Brandão de Galvão Correia, Ruben Isaac Dias da Silva e Carlos Eduardo da Silva Papa  
**Professores:** Dr. João Mello da Silva e Dr. Edison Ishikawa  
**Natureza:** cadeia de documentos de **início e planejamento** de um projeto hipotético, orientada pelo PMBOK 8 e pelo guia sob medida da P4A. Não é evidência de que o gêmeo digital foi construído, implantado ou validado, nem de que o projeto foi autorizado.

## Resumo

Este relatório explicita os marcos iniciais de um projeto de gêmeo digital da Reciclagem 1 (R3): **implantar a configuração DSQ1 — registro e visibilidade — em uma cooperativa-piloto**. Os cinco marcos formam uma cadeia coerente: *necessidades e lacunas → business case → plano de gestão de benefícios → termo de abertura → plano de gestão do projeto*. A necessidade parte de uma carência descrita para o componente: na triagem manual, a cooperativa conhece em geral só o peso total do dia, o que impede reagir à variabilidade do fluxo e dificulta comprovar massas. O *business case* identifica cinco alternativas, avalia A0–A3 e recomenda provisoriamente uma ferramenta simples de registro, com operação desconectada e privacidade desde o desenho; a comparação é qualitativa e foi submetida a uma verificação de sensibilidade dos pesos; define também as condições para decidir se vale iniciar. O plano de benefícios apresenta seis benefícios, com indicadores, linha de base a obter, responsável e forma de acompanhamento após a entrega. O termo de abertura e o plano de gestão aplicam as regras do guia da P4A (dez decisões e três portões de decisão, com os processos de Privacidade PV01–PV08 da consolidação P3C), numa sequência de 12 semanas em que cada portão tem pré-requisitos explícitos, e declaram, a cada ponto, o que é fato do material da disciplina, o que é hipótese do grupo e o que ainda precisa ser obtido. Não há patrocinador, orçamento, medição nem autorização reais: o termo é uma **proposta acadêmica não assinada**, e as estimativas são hipóteses de trabalho. O relatório final (§10) segue o formato do PMBOK 6, item 4.7.3.3, aplicado ao trabalho acadêmico de preparar os marcos.

**Palavras-chave:** gêmeo digital; reciclagem via cooperativas; *business case*; gestão de benefícios; termo de abertura; plano de gestão do projeto; PMBOK 8; privacidade.

## 1. Objeto, fonte e método

**Pergunta central.** Que necessidade justifica o projeto R3 escolhido, que benefícios ele deve produzir, quem o autoriza e como será gerido?

**O que este relatório é e não é.** É um conjunto de **documentos de início e planejamento** de um projeto delimitado. Não relata execução. Segundo o PMBOK 8, o *business case* e o plano de gestão de benefícios são **documentos de negócio**, desenvolvidos antes do início do projeto e consultados depois do término; podem alimentar o desenvolvimento do termo de abertura [1]. O termo de abertura autoriza formalmente o projeto e dá ao gerente a autoridade para aplicar recursos [1]. O plano de gestão do projeto descreve como o projeto será executado, monitorado, controlado e encerrado, e pode ser adaptado para conter só os componentes mais relevantes [1].

**Fontes.** (i) PMBOK 8 [1]. (ii) Guia sob medida da P4A para gêmeos digitais do R3 [2], de que este relatório aplica as fichas de decisão D1–D10, os portões G1–G3 e a matriz de 17 escolhas de adaptação. (iii) Descrições do componente: P2A e P2B [3, 4]. (iv) Consolidação GPH.SIPA (P3C) [10], que o guia aplica, e, como origem dos processos de Privacidade, a proposta da P3A e a síntese do PMBOK 8 da P3D [5, 6]. (v) Para o formato do relatório final (§10), o PMBOK 6, item 4.7.3.3 [11], conforme orientação do professor. (vi) Normas e literatura nas referências.

**Base: o guia da P4A com a P3C.** O guia da P4A aplica a consolidação GPH.SIPA (P3C, 25/11/2026) [10] e usa os processos de Privacidade **PV01–PV08, na ordem consolidada**: PV01 identificar titulares, dados pessoais e fluxos; PV02 planejar a gestão da privacidade; PV03 avaliar ameaças e impactos; PV04 planejar requisitos e controles; PV05 implementar controles e tratar incidentes; PV06 gerir transparência e direitos dos titulares; PV07 monitorar riscos, conformidade e práticas; PV08 encerrar ou transferir o tratamento de dados pessoais. A P3C é proposta acadêmica: não antecipamos como decisão aprovada o que é proposta, e as regras citadas devem ser reconferidas se a P3C ou o guia mudarem. No processo de adaptação do PMBOK 8 em quatro passos (1 abordagem inicial; 2 adaptar para a organização; 3 adaptar para o projeto; 4 melhoria contínua), o guia cobre os passos 1 e 2 e esta P4B realiza o **passo 3, adaptar para o projeto** (Tabela 3 da P4A [2]); nenhuma melhoria contínua foi implantada.

**Tabela 1 — Rótulos de condição usados nos cinco marcos.**

| Rótulo | Significa | Tratamento |
| --- | --- | --- |
| **[DISC]** | Fato do material da disciplina ou das descrições P2A/P2B | Citado com fonte; não verificado em campo |
| **[GUIA]** | Regra ou escolha do guia da P4A (ficha D1–D10, linha da matriz, portão G1–G3) | Rastreado à ficha |
| **[HIP]** | Hipótese ou decisão provisória do grupo, sem base empírica | Explicitada; a validar |
| **[OBTER]** | Dado inexistente que o projeto deverá obter (linha de base, orçamento, aceite) | Com plano para obter |
| **[PMI]** | Conceito ou exigência do PMBOK 8 | Oficial |

**Método.** (1) Delimitamos um único projeto antes de preencher os documentos (§2). (2) Partimos da necessidade (§3) e, a cada marco, perguntamos: que decisão este documento sustenta, que dado exige, que regra do guia o orienta? (3) Cada marco alimenta o seguinte: a necessidade define as alternativas do *business case*; a opção recomendada e seus benefícios alimentam o plano de benefícios; ambos alimentam o termo de abertura; o termo orienta o plano de gestão. (4) Uma tabela de consistência (§8) confere objetivos, indicadores, prazos, custos, responsáveis e riscos nos cinco marcos. Termos originais em inglês aparecem em itálico; traduções são de trabalho.

**Limites do método.** Sem entrevista, medição ou dado de cooperativa real. Valores numéricos são hipóteses ou metas ilustrativas, sempre rotulados.

## 2. Delimitação do projeto

### 2.1 Projeto escolhido

> **Projeto DSQ1-Piloto:** implantar a configuração **DSQ1 — registro e visibilidade** do gêmeo digital do R3 em **uma cooperativa-piloto** (a cooperativa hipotética **CH-1**, no Distrito Federal, a mesma do cenário do guia da P4A), com operação própria da cooperativa ao final.

**Por que DSQ1.** A configuração DSQ1 está no primeiro nível da cadeia (modelo → sombra) e tem como critério de avanço "registros completos e conferidos por um período a definir" [DISC, P2B]. Ela é a base de dados das configurações seguintes, tem o menor risco à pessoa (não usa câmera nem biometria) e é a que melhor cabe em uma cooperativa com pouca folga de recursos [GUIA, ficha D1: iniciar só incremento que se consegue sustentar].

**O que o projeto entrega (alto nível).** Uma ferramenta simples de registro de pesagens de entrada, produção de fardos, rejeitos, estoque e vendas, com operação desconectada; um painel de visibilidade para os cooperados; um relatório de conciliação para prestação de contas e, quando aplicável, certificação; treinamento e canal de dúvidas; e o pacote de transição à operação da cooperativa.

**Dentro do escopo.** Registro e visibilidade agregados; inventário de dados e decisão de privacidade; treinamento; transição; avaliação de prontidão para a DSQ2.

**Fora do escopo.** DSQ2 (câmera na esteira), DSQ3 (rede de cooperativas), agentes A3 e A4, qualquer monitoramento individual de catadores, integração de dados de moradores (DM), qualquer ranking de pessoas, e a operação diária do galpão. Essas partes só entram por **novo ciclo de decisão (G1)** [GUIA].

### 2.2 Hipóteses de delimitação

**Tabela 2 — Hipóteses de delimitação do projeto DSQ1-Piloto (H1–H8).**

| ID | Hipótese | Condição | Como se valida |
| --- | --- | --- | --- |
| H1 | Existe uma cooperativa disposta a ser piloto | [HIP] CH-1 é fictícia | Conversa formal com coordenação e assembleia |
| H2 | A coordenação da cooperativa pode patrocinar e a assembleia autoriza | [HIP] | Ata de assembleia |
| H3 | A equipe de projeto é da universidade, em tempo parcial, com um ponto focal da cooperativa | [HIP] | Acordo de colaboração |
| H4 | Existe recurso mínimo (próprio, parceiro ou edital) para equipamentos e conectividade | [OBTER] | Cotação e fonte de recurso |
| H5 | A cooperativa já pesa a entrada e os fardos em balança, com registro em papel ou planilha | [HIP] baseada na carência descrita em [DISC] | Observação no galpão |
| H6 | O DSQ1 não tratará imagens, biometria nem dados por pessoa além do mínimo de operadores | [GUIA] decisão de escopo | Lista preliminar em G1; inventário completo (PV01) e G2 |
| H7 | O período de linha de base é de quatro semanas e o de operação em paralelo, de três semanas | [HIP] | Calibrar com a coordenação |
| H8 | Se houver tratamento de dados pessoais identificáveis de cooperados ou operadores, a LGPD [7] se aplica; fluxos e bases legais ainda precisam ser verificados | [HIP] quanto aos fluxos; regra legal [7] | Inventário, análise jurídica e encarregado de dados |

## 3. Marco 1 — Necessidades e lacunas

### 3.1 Situação atual do R3 (fatos do material da disciplina)

- O R3 reúne cooperativas que fazem coleta seletiva (C1), triagem (T1), transformação (T2) e comercialização (C2); gera trabalho e renda para catadores, desvio de resíduos do aterro e retorno de materiais à cadeia [DISC, P2B].
- Na triagem manual, em geral só se conhece o **peso total recebido no dia**; a produtividade só pode ser verificada pela quantidade separada ao longo de vários dias, o que impede reagir rapidamente à variabilidade do fluxo [DISC, P2B, a partir de Giel e Dąbrowska [8]].
- Há perda de informação nas passagens: o que chega é conhecido no agregado; a produção da triagem só aparece na pesagem dos fardos; a venda é registrada em notas, sem ligação com a composição do que entrou [DISC, P2B].
- O Decreto 11.413/2023 institui certificados no âmbito dos sistemas de logística reversa e prevê ações prioritariamente orientadas a catadores e cooperativas; o Decreto 11.414/2023 institui o Programa Pró-Catadoras e Pró-Catadores [9]. Para uma cooperativa que participe de certificação ou preste contas de massas, registros rastreáveis são relevantes; a participação da CH-1 ainda é hipótese a verificar.
- A escala de contexto do DF: mais de 53 mil toneladas de resíduos secos coletados em 2023; 42 contratos com 31 organizações e 1.004 catadores em 2024; valores anuais contratados de R$ 14 milhões a R$ 53 milhões entre 2019 e 2023 [DISC, P2B]. Servem de ordem de grandeza, não de descrição de CH-1.
- O gêmeo digital do R3 evolui por configurações; a DSQ1 exige registros completos e conferidos [DISC, P2B].

### 3.2 Problema ou oportunidade

**Problema proposto.** A CH-1 hipotética pode não ter **registro suficientemente detalhado, conferível e visível** da entrada, da produção, dos rejeitos, do estoque e da venda; isso pode atrasar decisões, dificultar a prestação de contas e limitar a base de dados para evoluir o gêmeo. A dimensão da lacuna precisa ser verificada no galpão.

**Oportunidade.** Um registro digital simples, com privacidade desde o desenho, pode criar a base de dados das configurações seguintes e dar visibilidade aos próprios cooperados, sem vigilância individual.

### 3.3 Pessoas afetadas

**Tabela 3 — Pessoas afetadas pelo projeto e condição de cada afirmação.**

| Parte | Como é afetada | Condição |
| --- | --- | --- |
| Cooperados e catadores | Usam e são titulares de dados; sua renda depende do rateio e do desempenho | [DISC] |
| Coordenação e assembleia | Decidem sobre mudanças; respondem pela cooperativa e pelos dados | [DISC] |
| SLU | Contrata e recebe prestação de contas | [DISC] |
| Compradores | Recebem registros de venda | [DISC] |
| Equipe de projeto (universidade) | Implanta e apoia | [HIP] |
| Encarregado de dados | Apoia decisões de privacidade | [GUIA] |
| Moradores e DM | Fora do escopo do DSQ1; interface futura | [DISC] |

### 3.4 Evidências disponíveis, limitações e lacunas

**Tabela 4 — Necessidades, lacunas e diferença entre situação atual e desejada.**

| ID | Necessidade | Situação atual (fato ou hipótese) | Situação desejada | Lacuna | Evidência e limite |
| --- | --- | --- | --- | --- | --- |
| N1 | Conhecer o que entra, sai e fica | Só o peso total do dia é conhecido [DISC] | Registro por lote, material e turno | Granularidade e frequência | Carência descrita em literatura e P2B; não medida em CH-1 |
| N2 | Conciliar massas para prestação de contas e eventual certificação | Venda registrada sem ligação com a composição de entrada [DISC] | Conciliação por período de entradas, fardos, rejeitos, variação de estoque e vendas | Ligação entre etapas | Decreto 11.413/2023 [9]; aplicabilidade e dados de CH-1 a verificar |
| N3 | Transparência ao cooperado | O painel não existe [HIP] | Cooperado vê o que é registrado e a produção agregada | Visibilidade e confiança | Princípio de transparência da P2B; sem pesquisa com cooperados |
| N4 | Base para evoluir o gêmeo | Sem registros completos [HIP] | Registros conferidos por período definido | Base de dados | Critério de avanço da DSQ1 [DISC] |
| N5 | Proteger titulares sem perder gestão | Inventário preliminar de dados da P2B [DISC] | Inventário validado; controles por dado | Validação jurídica e com a cooperativa | Bases legais são hipóteses [DISC] |

### 3.5 Fatos e suposições

**Fatos do material da disciplina:** carência descrita para o R3, marco normativo, escala de contexto, critério de avanço da DSQ1 e inventário preliminar. **Suposições do grupo:** a situação de CH-1 (H5), a ausência de painel, a participação em certificação, a existência de um piloto (H1–H3) e a disponibilidade de recurso (H4). A diligência prévia a G1 busca **verificar essas suposições** por observação e conversa; o termo de abertura só poderá ser assinado depois disso.

### 3.6 Como este marco alimenta os seguintes

N1–N5 definem as **alternativas** do *business case* (§4), os **benefícios** que precisam ser medidos (§5), os **objetivos** e riscos iniciais do termo (§6) e a linha de base do plano (§7).

## 4. Marco 2 — *Business case*

O *business case* é um estudo documentado de viabilidade econômica e de valor, que serve de base para autorizar ou não as atividades seguintes e pode resultar em decisão de **seguir ou não seguir** [1]. Aqui ele responde: que alternativas existem para atender N1–N5, qual recomendamos e por quê, e **vale iniciar?** (portão G1 do guia [GUIA, D1]).

### 4.1 Alternativas consideradas

**Tabela 5 — Alternativas para atender N1–N5.**

| ID | Alternativa | Descrição | Condição |
| --- | --- | --- | --- |
| A0 | Não fazer | Manter pesagem e registros como estão | Linha de comparação |
| A1 | Melhorar o processo manual | Padronizar planilha e caderno, com digitação semanal e conferência em assembleia; sem ferramenta nova | [HIP] |
| A2 | **Registro digital mínimo (DSQ1)** | Ferramenta simples, offline, de pesagem, fardos, estoque e vendas; painel agregado ao cooperado; relatório de conciliação; treinamento e transição | [GUIA] DSQ1 |
| A3 | Ir direto à sombra instrumentada (DSQ2) | Incluir câmera na esteira e estimativa automática de composição já na primeira implantação | [DISC] DSQ2; exige RIPD antes [DISC, P2B] |
| A4 | Solução pronta de terceiros | Contratar sistema comercial de gestão de cooperativas | [OBTER]; alternativa identificada, sem pesquisa de produtos, cotação ou avaliação de aderência |

### 4.2 Critérios e comparação

Os critérios decorrem das necessidades (§3) e do guia: aderência a N1–N5, risco à pessoa (privacidade e renda do catador), custo e esforço, prazo até o primeiro benefício, capacidade de a cooperativa sustentar a solução, e prontidão para a próxima configuração. A0, A1 e A3 correspondem às opções que o cenário da P4A já considera (processo manual, câmera na esteira) e A2 à DSQ1, que a P4A indica como projeto-candidato (§8 da P4A [2]); A4 é acrescentada aqui e não consta na P4A. A tabela usa uma escala ordinal **1 (fraco) a 3 (forte)** e é **julgamento do grupo**, não medição. A4 foi identificada, mas **não foi pesquisada**: fica sem nota e fora das somas até haver produto concreto, demonstração e cotação.

**Tabela 6 — Comparação qualitativa das alternativas (julgamento do grupo).**

| Critério | A0 | A1 | A2 | A3 | A4 |
| --- | :-: | :-: | :-: | :-: | :-: |
| Aderência às necessidades N1–N5 | 1 | 2 | 3 | 3 | — |
| Baixo risco à pessoa | 3 | 3 | 3 | 1 | — |
| Baixo custo e esforço | 3 | 3 | 2 | 1 | — |
| Prazo até o primeiro benefício | 1 | 2 | 2 | 1 | — |
| Sustentabilidade pela cooperativa | 3 | 2 | 2 | 1 | — |
| Prontidão para a DSQ2 | 1 | 1 | 3 | 3 | — |

*Leitura:* A0 não atende às necessidades; A1 é barata e simples, mas mantém registros manuais dispersos e atualização semanal, insuficientes para a visibilidade diária pretendida; A3 atende mais, mas concentra maior risco à pessoa (imagens) e custo, e antecipa a configuração que o guia condiciona a RIPD. **A4 não pode ser comparada por nota**: faltam verificação de funções, operação offline, custos totais, suporte, portabilidade e tratamento de dados. A2 equilibra aderência, risco, custo e prontidão **entre A0–A3**, segundo julgamento preliminar do grupo.

**Soma e sensibilidade.** Para as alternativas **avaliadas (A0–A3)**, a soma simples das seis notas (pesos iguais) dá A0 = 12, A1 = 13, **A2 = 15** e A3 = 10. Como os pesos não foram calibrados com a cooperativa, repetimos a soma com pesos alterados (Tabela 7). A2 permanece à frente das alternativas avaliadas quando se dobra o peso de "baixo risco à pessoa", de "baixo custo e esforço" ou de "sustentabilidade pela cooperativa". A1 ultrapassa A2 quando o peso de "baixo custo e esforço" supera a soma do peso de "aderência às necessidades" com o dobro do de "prontidão para a DSQ2" (por exemplo, custo com peso 4 e os demais com peso 1). Com aderência e prontidão zeradas, A0 e A1 empatam e superam A2. A justificativa é **qualitativa**: notas ordinais de julgamento do grupo, sem valor financeiro (§4.4). **A4 não integra esta conclusão de sensibilidade.** Como referência aritmética, e não como estimativa das notas de A4, que são desconhecidas: com pesos iguais, A4 só igualaria A2 se somasse 15 dos 18 pontos possíveis e só a superaria com 16 ou mais, isto é, com quase todas as notas máximas.

**Tabela 7 — Soma e sensibilidade (julgamento do grupo).** *Soma das notas da Tabela 6 multiplicadas pelos pesos; peso 1 salvo indicação.*

| Cenário de pesos | A0 | A1 | A2 | A3 | A4 | Primeira |
| --- | :-: | :-: | :-: | :-: | :-: | :-: |
| Pesos iguais | 12 | 13 | **15** | 10 | — | A2 |
| "Baixo risco à pessoa" ×2 | 15 | 16 | **18** | 11 | — | A2 |
| "Baixo custo e esforço" ×2 | 15 | 16 | **17** | 11 | — | A2 |
| "Sustentabilidade pela cooperativa" ×2 | 15 | 15 | **17** | 11 | — | A2 |
| "Baixo custo e esforço" ×4 (ponto de virada) | 21 | **22** | 21 | 13 | — | A1 |
| "Aderência" e "prontidão" com peso 0 | 10 | 10 | 9 | 4 | — | A0 = A1 |

### 4.3 Opção recomendada e justificativa

**Recomendação provisória: A2, com A1 como alternativa de contingência.** A2 tem a maior soma **entre A0–A3** com pesos iguais e nos três cenários de peso dobrado (Tabela 7); a ordem muda se custo receber peso 4 ou se aderência e prontidão forem desprezadas. **A4 permanece aberta:** antes da decisão G1, pesquisar ao menos uma solução identificada, solicitar demonstração e cotação de implantação e operação, verificar funções N1–N5, uso offline, exportação/portabilidade, suporte e governança de dados; então pontuá-la pelos mesmos critérios e recalcular a comparação. Sem essa diligência, a superioridade de A2 sobre A4 **não está demonstrada**. Se G1 não for atendido (por exemplo, C2, sem responsável de operação, ou C3, sem recurso mínimo), A1 pode ser proposta à cooperativa como melhoria de processo, sem ferramenta nova; sua execução também depende de autorização.

**Ligação com a necessidade.** A2 atende N1 e N2 com registro por lote, material e turno e conciliação; N3 com painel agregado; N4 com a base de dados e os critérios de avanço da DSQ1; N5 com inventário, avaliação de impacto e controles antes de iniciar o tratamento de dados pessoais do DSQ1 [GUIA, fichas D2 e D4].

### 4.4 Valor esperado

Os benefícios esperados estão detalhados no plano de benefícios (§5): visibilidade do registro (B1), rastreabilidade de massa (B2), transparência ao cooperado (B3), base para a DSQ2 (B4) e privacidade verificável (B5). A renda do catador e o desvio de aterro (B6) são **benefícios futuros**, não atribuíveis diretamente à DSQ1; entram como direção, não como meta do projeto. Valor financeiro **não foi estimado**; qualquer cálculo (por exemplo, valor presente líquido) depende de dados de custo e de receita de CH-1 que não existem [OBTER].

### 4.5 Custos e esforço estimados

Não há orçamento aprovado nem cotação. A estrutura de custos abaixo mostra **o que precisa ser cotado**; o esforço é uma **hipótese de ordem de grandeza** do grupo, a calibrar.

**Tabela 8 — Estrutura de custos e esforço do projeto DSQ1-Piloto.**

| Item | O que cobre | Custo | Esforço (hipótese do grupo) |
| --- | --- | --- | --- |
| Equipamentos | Balança conectada ou adaptação da existente; dispositivo para registro (tablet ou celular); proteção física | [OBTER] cotar | 1 pessoa-semana de especificação e compra |
| Conectividade e energia | Operação desconectada; sincronização quando houver rede | [OBTER] cotar | Incluído na instalação |
| Desenvolvimento e configuração | Modelo de dados; ferramenta de registro; painel; relatório de conciliação | [OBTER] | 6 a 8 pessoas-semana |
| Treinamento e comunicação | Capacitação no posto; assembleias; guia de uso | [OBTER] | 2 pessoas-semana |
| Privacidade | Inventário, avaliação de impacto, análise jurídica pontual | [OBTER] | 1 a 2 pessoas-semana |
| Gestão do projeto | Coordenação, portões, relatórios | [OBTER] | 3 pessoas-semana |
| Operação após o projeto | Manutenção, suporte, conectividade, revisão de dados | [OBTER] cotar; **responsável nomeado antes de G1** | Contínuo |

*Esforço total hipotético:* da ordem de 13 a 16 pessoas-semana (soma dos esforços acima), em 12 semanas calendário. Não é estimativa validada. **Regra de ajuste** [GUIA, ficha D5]: se o custo não couber no recurso disponível, reduz-se o escopo (painel mais simples) antes de ampliar o prazo; e o custo de operação após o projeto entra na decisão desde G1.

### 4.6 Riscos, restrições e premissas do *business case*

- **Riscos:** cooperativa-piloto não confirmada (H1); recurso insuficiente (H4); baixa adesão dos cooperados; registro percebido como vigilância; falha de conectividade; dependência de poucas pessoas.
- **Restrições:** LGPD; autonomia da cooperativa e decisão da assembleia [DISC]; inclusão produtiva dos catadores como filtro de projeto [DISC]; recursos limitados.
- **Premissas:** H1 a H8 (§2.2).

### 4.7 Critério para decidir se vale iniciar (portão G1)

O projeto **vale iniciar** se todas as condições abaixo forem atendidas; uma resposta "não sei" leva ao incremento de aprendizado ou à alternativa A1 [GUIA, ficha D1].

**Tabela 9 — Condições C1–C7 do portão G1 (vale iniciar).**

| Condição | Pergunta | Evidência |
| --- | --- | --- |
| C1 | A coordenação ou a assembleia aprovou iniciar? | Ata |
| C2 | Há responsável da cooperativa por operar o registro após o projeto? | Nome e aceite |
| C3 | Há recurso mínimo para equipamentos e conectividade? | Cotação dos itens críticos e fonte (obtidas nas semanas 1–2) |
| C4 | A necessidade N1–N2 foi **verificada** em CH-1? | Observação no galpão; linha de base iniciada |
| C5 | Os dados previstos não incluem imagem, biometria nem dado individual além do mínimo? | Lista preliminar dos dados previstos (declaração de escopo); o inventário completo (PV01) é pré-requisito de G2 |
| C6 | O risco residual à pessoa e à renda é aceitável com os controles previstos em alto nível (detalhados e testados até G2)? | Registro de risco aceito por responsável |
| C7 | A alternativa A4 foi investigada antes de concluir a recomendação? | Busca de mercado documentada; demonstração e cotação de solução comparável, com notas recalculadas, ou justificativa documentada de ausência de produto comparável |

A sequência completa dos portões e seus pré-requisitos está na Tabela 16 (§7.2).

### 4.8 Como este marco alimenta os seguintes

A opção A2, **provisória até a diligência C7**, e as condições C1–C7 alimentam o **termo de abertura** (propósito, escopo, critérios de aprovação, riscos iniciais); os benefícios B1–B5 alimentam o **plano de benefícios**. Se A4 superar A2, revisar esses documentos antes da assinatura.

## 5. Marco 3 — Plano de gestão de benefícios

O plano de gestão de benefícios descreve como e quando os benefícios serão entregues e os mecanismos para medi-los. Elementos típicos: benefícios-alvo, alinhamento estratégico, prazo de realização, responsável pelo benefício, métricas, premissas e riscos [1]. Os dados do *business case* e da avaliação de necessidades alimentam o plano, que deve permanecer alinhado ao termo de abertura e ao plano de gestão ao longo do ciclo de vida [1].

### 5.1 Alinhamento estratégico

O projeto contribui para a função do R3 (reciclagem via cooperativas com inclusão produtiva), para a cadeia de configurações do gêmeo (DSQ1 como base de DSQ2 e DSQ3) e para a prestação de contas e a rastreabilidade previstas no marco legal [DISC, P2B]. Em termos SIPA, serve à sustentabilidade (massa desviada e renda), à inovação (prontidão da DSQ1 antes da DSQ2), à privacidade (inventário e controles) e à análise de negócios (decisões por portão) [GUIA].

### 5.2 Benefícios, indicadores e metas

Linhas de base **não existem**: a primeira atividade do plano é obtê-las (§5.4). Metas são **ilustrativas**, a calibrar com a assembleia depois da linha de base. Nenhum benefício foi realizado.

**Tabela 10 — Benefícios pretendidos, indicadores e responsáveis.**

| ID | Benefício | Indicador (como medir) | Linha de base | Meta ilustrativa | Prazo de aferição | Responsável por medir e sustentar |
| --- | --- | --- | --- | --- | --- | --- |
| B1 | Visibilidade do que entra, é produzido e sai | % de lotes e fardos registrados no mesmo dia; atraso médio do registro | [OBTER] 4 semanas de observação do processo atual | ≥ 90% no mesmo dia | Medição na semana 11, após a operação em paralelo (semanas 8–10) | Ponto focal da cooperativa (mede); coordenação (sustenta) |
| B2 | Rastreabilidade de massa | % de períodos com conciliação documentada de entrada, fardos, rejeitos, variação de estoque e vendas | [OBTER] conciliação manual retroativa de um período | Diferenças explicadas e registradas em ≥ 95% dos períodos | Semana 11; depois mensal | Responsável de qualidade da cooperativa; equipe de projeto no início |
| B3 | Transparência ao cooperado | % de cooperados que conseguem explicar o que é registrado; dúvidas abertas versus resolvidas | [OBTER] pesquisa curta antes do painel | ≥ 80% explicam; dúvidas resolvidas na assembleia seguinte | Semana 11 e a cada trimestre | Coordenação; encarregado (apoio) |
| B4 | Base pronta para a DSQ2 | Critérios de avanço da DSQ1 atendidos: registros completos e conferidos pelo período definido | Não aplicável | Todos os critérios atendidos | Portão G3 (semana 11) | Gerente do projeto; assembleia (decide) |
| B5 | Privacidade verificável | % dos fluxos com finalidade e base legal registradas antes de operar; usos punitivos; pedidos de titulares atendidos no prazo | Inventário preliminar da P2B [DISC] | 100% dos fluxos; zero uso punitivo; pedidos no prazo acordado | Antes de G2; revisão trimestral | Encarregado de dados |
| B6 | Renda dos cooperados e desvio de aterro (**benefício futuro**) | Renda por cooperado; massa desviada | [OBTER] dados da cooperativa | Sem meta no DSQ1; direção a acompanhar | Após DSQ2/DSQ3 | Coordenação; programa P3RD |

### 5.3 Dependências, premissas e riscos dos benefícios

**Tabela 11 — Dependências, premissas e riscos dos benefícios.**

| Item | Descrição |
| --- | --- |
| Dependências | Responsável da cooperativa pelo registro (C2); balança funcional; adesão dos cooperados; acordo com o SLU sobre o formato de relatório |
| Premissas | H1–H8; a linha de base será obtida em quatro semanas; o registro será feito por turno e material, não por pessoa |
| Riscos aos benefícios | Registro incompleto por falta de rotina; percepção de vigilância; mudança de coordenação; falta de manutenção após o projeto |

### 5.4 Como obter a linha de base

1. Observar, por quatro semanas, apenas totais operacionais agregados já disponíveis (entrada, fardos, rejeitos, estoque e vendas), sem identificadores de pessoas e sem alterar o processo atual (B1, B2). A verificação anterior a G1 é diligência de pré-projeto; sua continuidade depende da autorização da cooperativa.
2. Fazer conciliação manual retroativa de um período para estimar diferenças (B2). Entrada, fardos e vendas não são massas diretamente iguais: rejeitos, estoque, perdas, umidade e diferenças de período precisam ser registrados ou explicados.
3. Aplicar a pesquisa curta e conversar em assembleia sobre o que os cooperados sabem do registro **após G2**, com finalidade, base legal e controles definidos (B3).
4. Confirmar com o encarregado de dados o inventário e as bases legais (B5).

### 5.5 Como acompanhar após a entrega

**Tabela 12 — Acompanhamento dos benefícios após a entrega.**

| Mecanismo | Frequência | Responsável | Registro |
| --- | --- | --- | --- |
| Painel da própria cooperativa (B1, B2) | Semanal | Ponto focal | Painel e ata mensal |
| Conciliação formal | Mensal | Responsável de qualidade | Relatório de conciliação |
| Pesquisa e assembleia (B3) | Trimestral | Coordenação | Ata |
| Revisão de privacidade (B5) | Trimestral e a cada mudança de dado, finalidade ou fornecedor | Encarregado | Registro de revisão |
| Avaliação de prontidão para DSQ2 (B4) e revisão de B6 | A cada decisão de novo ciclo | Assembleia | Registro de portão G1 do ciclo seguinte |

O plano de benefícios é revisado quando houver nova DSQ ou nova informação, e se mantém alinhado ao termo de abertura e ao plano de gestão [1].

### 5.6 Como este marco alimenta os seguintes

B1–B5 viram **objetivos mensuráveis** e **critérios de aprovação** do termo (§6) e **indicadores de monitoramento** do plano de gestão (§7). A linha de base é a primeira entrega do cronograma.

## 6. Marco 4 — Termo de abertura do projeto

O termo de abertura é o documento emitido pelo iniciador ou patrocinador que **autoriza formalmente** a existência do projeto e dá ao gerente a autoridade para aplicar recursos; deve conter informação de alto nível (propósito, objetivos mensuráveis e critérios de sucesso, requisitos de alto nível, descrição, fronteiras e principais entregas, risco geral, cronograma resumido de marcos, partes interessadas, requisitos de aprovação) [1, Tabela 4-1]. Em abordagens adaptativas, pode ser mais enxuto [1]; neste projeto adotamos um termo curto, de uma a duas páginas de conteúdo, coerente com a ficha D1 do guia [GUIA].

> **Status do documento: PROPOSTA ACADÊMICA, NÃO ASSINADA.** Não houve autorização real. Os campos de aprovação ficam em branco e só poderão ser preenchidos se a coordenação ou a assembleia de uma cooperativa efetivamente autorizar.

### 6.1 Termo de abertura — projeto DSQ1-Piloto

**Tabela 13 — Termo de abertura do projeto DSQ1-Piloto (proposta não assinada).**

| Campo | Conteúdo |
| --- | --- |
| **Título** | Implantação da configuração DSQ1 (registro e visibilidade) do gêmeo digital do R3 em cooperativa-piloto |
| **Propósito** | Dar à cooperativa registro conferível e visível de entrada, produção, estoque e venda, com privacidade desde o desenho, formando a base de dados do gêmeo digital [§3, §4] |
| **Objetivos mensuráveis** | **O1** registro digital em operação paralela na cooperativa nas semanas 8–10, com ≥ 90% dos lotes e fardos registrados no mesmo dia, medido na semana 11 (B1); **O2** relatório de conciliação emitido, com diferenças explicadas em ≥ 95% dos períodos, até a semana 11 (B2); **O3** painel agregado compreendido por ≥ 80% dos cooperados pesquisados, até a semana 11 (B3); **O4** critérios de avanço da DSQ1 atendidos e prontidão para a DSQ2 avaliada no portão G3 (B4); **O5** nenhum novo tratamento de dados pessoais do DSQ1 antes do portão G2 e 100% dos fluxos com finalidade e base legal validadas antes de operar (B5); **O6** operação transferida a responsável nomeado até a semana 12. Metas **ilustrativas**, a calibrar após a linha de base |
| **Requisitos de alto nível** | Operação desconectada; uso simples no galpão; registro por lote, material e turno, **não por pessoa**; painel agregado; conciliação; trilha de auditoria; canal de dúvidas e direitos; inclusão produtiva preservada |
| **Descrição e fronteiras** | Seção 2.1: dentro, DSQ1; fora, DSQ2 e DSQ3, câmera, biometria, ranking, agentes A3 e A4, integração com DM |
| **Principais entregas** | **E1** inventário de dados e decisão de privacidade (PV01–PV04); **E2** modelo de dados e regras de registro; **E3** ferramenta de registro offline; **E4** painel de transparência agregado; **E5** relatório de conciliação para prestação de contas; **E6** treinamento, guia de uso e canal de dúvidas; **E7** pacote de transição, lições e avaliação de prontidão para DSQ2 |
| **Premissas** | H1 a H8 (§2.2) |
| **Restrições** | LGPD; decisão da assembleia; recursos limitados e ainda não identificados; prazo hipotético de 12 semanas; inclusão produtiva |
| **Riscos iniciais** | Ver Tabela 17 (RS1 a RS10). Os cinco mais relevantes: cooperativa não confirmada (RS1), recurso insuficiente (RS2), percepção de vigilância (RS3), uso punitivo dos dados (RS4), ausência de responsável pós-projeto (RS10) |
| **Cronograma resumido de marcos** | M1 G1 (semana 2); M2 plano integrado preliminar (semana 4); M3 G2 e aprovação dos controles de privacidade (fim da semana 5); M4 modelo de dados validado em assembleia (semana 5); M5 ferramenta aceita (fim da semana 7), seguida da operação em paralelo nas semanas 8–10; M6 G3 (semana 11); M7 transição e encerramento (semana 12). Hipótese |
| **Orçamento** | **Sem recursos pré-aprovados.** Estrutura de custos na Tabela 8; valores a cotar [OBTER] |
| **Partes interessadas principais** | Cooperados e catadores; coordenação e assembleia; ponto focal; SLU; compradores; encarregado de dados; equipe de projeto |
| **Patrocinador proposto** | Coordenação da cooperativa-piloto, com autorização da assembleia (H2) |
| **Gerente de projeto proposto** | A designar entre a equipe da universidade; **ponto focal** da cooperativa como contraparte (H3) |
| **Critérios de aprovação do projeto** | O1 a O6 atendidos ou com desvio explicado e aceito; portões G1, G2 e G3 registrados; responsável de operação nomeado; destino dos dados decidido; o que constitui sucesso e quem declara é a **assembleia**, com base em B1 a B5 |
| **Autoridade de decisão** | Portões G1, G2 e G3 e mudanças de finalidade, dado ou fornecedor: coordenação ou assembleia. Mudanças pequenas de cronograma e de tarefa: gerente do projeto. Aceitação de risco residual de privacidade: coordenação, com parecer do encarregado |
| **Aprovação** | Patrocinador: ________ Data: ____ · Gerente: ________ Data: ____ · **[NÃO OBTIDA]** |

### 6.2 Coerência com os marcos anteriores

O propósito e os requisitos vêm das necessidades N1–N5; as entregas e a opção, do *business case* (A2 provisória até C7); os objetivos e os critérios de aprovação, dos benefícios B1–B5; as condições para assinar o termo são as condições C1–C7 do portão G1. Se uma condição C não for atendida, o termo **não deve ser assinado**.

## 7. Marco 5 — Plano de gestão do projeto

O plano descreve como o projeto será executado, monitorado, controlado e encerrado; é um documento vivo e pode ser adaptado para conter apenas os componentes mais relevantes [1]. Seguimos a abordagem do guia da P4A: **híbrida por configuração**, com planejamento preditivo do que é regulado ou de alto custo de erro (inventário, privacidade, requisitos legais, marcos) e entrega incremental do que depende de aprendizado de campo (interface, treinamento, calibração) [GUIA, §4.2 da P4A]. Como o projeto é pequeno, planos de escopo e cronograma são reunidos [GUIA, linha 17 da P4A], e cada componente abaixo aponta a regra do guia que sustenta a decisão.

### 7.1 Visão dos componentes e regras do guia

**Tabela 14 — Componentes do plano de gestão e regra do guia da P4A que os sustenta.**

| Componente | Decisão principal | Regra do guia | Critério de aceitação | Responsável | Pendência |
| --- | --- | --- | --- | --- | --- |
| Escopo e requisitos | Escopo de §2.1 com lista de **exclusões** (sem ranking, sem vigilância individual, sem câmera); requisitos de rastreabilidade e simplicidade | Ficha D3; linhas 2 e 9 | Requisitos priorizados e aprovados pela coordenação; exclusões registradas | Gerente; catadores; coordenação | Validar requisitos em oficina no galpão |
| Cronograma | Doze semanas, marcos M1–M7, critérios de avanço = condições dos portões; pré-requisitos na Tabela 16 | Ficha D5; linha 7 | Marcos com critério verificável | Gerente | Calibrar semanas com a coordenação |
| Custos | Orçamento por item (Tabela 8), reserva e custo de privacidade explícito | Ficha D5; linha 5 | Cotação e fonte de recurso verificadas em G1 (C3); orçamento aprovado antes de iniciar a ferramenta (semana 5) | Gerente; tesouraria | Cotar e fixar fonte de recurso |
| Qualidade | Métricas de qualidade e conciliação de pesagem; divergência validada por pessoa | Ficha D8; linha 9; princípio 3QPD [PMI] | Completude e divergência dentro da meta; relatório de qualidade | Responsável de qualidade da cooperativa | Definir metas após linha de base |
| Recursos | Equipe universitária em tempo parcial; ponto focal; treinamento no posto; nenhum recurso depende de uma só pessoa | Fichas D5 e D8; linhas 4 e 12 | Papéis nomeados; plano de substituição | Gerente; coordenação | Nomear pessoas |
| Comunicações | Canais simples (assembleia, painel no galpão, mensagem curta); transparência sobre o que é registrado | Ficha D7; linhas 4 e 6 | Cooperados explicam o que é registrado | Gerente; coordenação | Definir calendário de assembleias |
| Riscos | Registro único (Tabela 17) com dano à pessoa e à renda; gatilhos; revisão em cada portão | Ficha D6; linha 11 | Todo risco alto com resposta e responsável | Gerente; encarregado | Calibrar escala após linha de base |
| Partes interessadas | Registro incluindo titulares (cooperados, operadores); estratégia para quem está fora do projeto (moradores, via DM, **só como interface futura**) | Ficha D2; Tabela 31 da P4A | Registro aprovado | Gerente; encarregado | Confirmar quem é o encarregado |
| Aquisições | Compra de equipamentos com cotação e aceite documentados; formalização proporcional às obrigações aplicáveis; cláusulas de dados em qualquer serviço de terceiros | Linha 6; linha 16 não dispensa o processo porque há compra | Cotação, aceite e instrumento exigido no caso; cláusula de dados | Gerente | Identificar fornecedores e regras aplicáveis |
| Mudanças | Regra de §7.4 | Ficha D9; linhas 1 e 8 | Mudança decidida e registrada | Coordenação; gerente | — |
| Benefícios | Plano do marco 3 incorporado; indicadores B1–B5 monitorados | Fichas D9 e D10 | Aferição nos prazos | Ponto focal; encarregado | Obter linha de base |
| Privacidade | PV01–PV08 aplicados; inventário completo (PV01) e avaliação de impacto (PV03) antes de iniciar tratamento de dados pessoais do DSQ1 em G2 | Fichas D2, D4, D8 e D10; Tabelas 29 a 31 da P4A | G2 registrado; controles com evidência | Encarregado; gerente | Decidir sobre RIPD (§7.3) |

### 7.2 Cronograma de marcos e portões

**Tabela 15 — Cronograma de marcos (hipótese de 12 semanas).**

| Semana | Atividades principais | Marco ou portão | Ficha |
| --- | --- | --- | --- |
| 1–2 | Diligência prévia autorizada pela cooperativa: verificar H1–H5 e C1–C7; **cotação dos itens críticos**, fonte de recurso e pesquisa de A4 (§4.3); lista preliminar dos dados previstos (sem imagem, biometria nem dado individual); iniciar observação agregada, sem dados pessoais, para linha de base de quatro semanas | **M1 · G1 vale iniciar** (fim da semana 2); termo só é assinado após G1 | D1 |
| 2–4 | Partes interessadas e titulares; **inventário completo (PV01)**; escopo e requisitos; planos integrados | **M2** plano integrado preliminar (semana 4), sujeito a G2 | D2, D3, D5–D7 |
| 4–5 | Plano de privacidade (PV02); avaliação de impacto e decisão sobre RIPD (PV03); requisitos e controles (PV04); validação de bases legais | **M3 · G2 pode tratar dados pessoais do DSQ1** (fim da semana 5) | D4 |
| 5 | Modelo de dados e regras de registro validados em assembleia | **M4** (semana 5) | D3, D8 |
| 5–7 | Ferramenta de registro, painel, conciliação, com dados fictícios até G2; treinamento no posto; pesquisa de B3 após G2 | **M5** ferramenta aceita (fim da semana 7) | D8 |
| 8–10 | Operação em paralelo ao processo atual por três semanas, só com a ferramenta aceita (M5) e G2 atendido; conferência de registros | — | D8, D9 |
| 11 | Medição de B1–B5; avaliação de prontidão para a DSQ2 | **M6 · G3 avançar ou repetir** | D9 |
| 12 | Transição à cooperativa; destino dos dados; lições; relatório final | **M7** encerramento | D10 |

**Tabela 16 — Sequência e pré-requisitos dos portões.**

| Portão | Semana | Decide | Pré-requisitos | Evidência | Se não for atendido |
| --- | --- | --- | --- | --- | --- |
| G1 | Fim da 2 | Se vale iniciar e se o termo pode ser assinado | Necessidades verificadas em CH-1 (marco 1); *business case* com recomendação recalculada após diligência de A4 (marco 2); cotação dos itens críticos e fonte; lista preliminar dos dados previstos; responsável de operação; ata | Condições C1–C7 com as evidências da §4.7 | Termo não assinado; repetir a diligência ou propor A1 (§4.3); nenhum dado pessoal tratado |
| G2 | Fim da 5 | Se o projeto pode tratar dados pessoais do DSQ1 | G1 atendido; inventário completo (PV01, até a semana 4); plano de privacidade (PV02); avaliação de impacto e decisão sobre RIPD (PV03); requisitos e controles (PV04); bases legais a validar com o encarregado | Registro da decisão, inventário, plano e controles com responsável | Ferramenta só com dados fictícios; revisar escopo ou controles; operação em paralelo não começa |
| G3 | Semana 11 | Avançar para nova DSQ ou repetir | M5 (ferramenta aceita) e operação em paralelo (semanas 8–10) concluídas; linha de base obtida | Medição de B1–B5 contra a linha de base; risco residual aceito; nenhuma nova finalidade sem avaliação (§7.4) | Repetir a operação ou ajustar; encerrar sem avançar; nova finalidade volta à ficha D4 e a novo G1 |

### 7.3 Privacidade no plano

O inventário de dados do projeto, em hipótese, inclui: dados de identificação mínima dos operadores do registro e **trilha de auditoria** (que é, em si, dado pessoal dos operadores); registros de pesagem e produção **por turno e material**, sem identificar pessoa; vendas a compradores; e dados de contato do ponto focal. **Não há imagem, biometria nem dado por posto no DSQ1** (H6). A avaliação de impacto (PV03) decidirá se cabe RIPD; o guia exige RIPD antes da DSQ2 [GUIA, ficha D4] e o projeto recomenda, **por prudência, registrar a avaliação e a decisão mesmo sem RIPD formal**. O painel mostra **agregados**; não há ranking nem uso punitivo; pedidos de titulares são encaminhados ao controlador (a cooperativa) por canal definido. O destino dos dados ao encerrar é decidido em D10 (PV08). As bases legais são **hipóteses a validar com o encarregado de dados** [DISC, P2B].

### 7.4 Gestão de mudanças

1. Todo pedido de mudança é registrado e classificado.
2. Se **muda finalidade, dado coletado, direção do fluxo ou fornecedor**, ou se **inclui câmera, biometria, ranking ou dado por pessoa**, volta à ficha D4 e exige decisão da coordenação ou assembleia **antes** de seguir [GUIA, ficha D9].
3. Se muda escopo ou prazo sem tocar em dados, decide a coordenação (se afeta marco) ou o gerente (se afeta tarefa).
4. Toda mudança atualiza o plano e, se for o caso, o termo e o plano de benefícios, mantendo os três alinhados [1].

### 7.5 Riscos iniciais

**Tabela 17 — Registro inicial de riscos (probabilidade e impacto são julgamentos do grupo: B baixo, M médio, A alto).**

| ID | Risco | P | I | Resposta | Gatilho | Responsável |
| --- | --- | :-: | :-: | --- | --- | --- |
| RS1 | Cooperativa-piloto não confirmada ou desiste | M | A | Contingência: A1; consultar outra cooperativa antes de G1 | Sem ata até a semana 2 | Gerente |
| RS2 | Recurso mínimo insuficiente | M | A | Reduzir escopo (painel simples); buscar parceiro; não ampliar prazo | Cotação > recurso disponível | Gerente; tesouraria |
| RS3 | Registro percebido como vigilância; resistência | M | A | Transparência; exclusões no escopo; painel agregado; assembleia | Dúvidas e recusas em assembleia | Coordenação |
| RS4 | Dados usados de forma punitiva ou para ranking | B | A | Regra de uso e proibição; decisão humana; auditoria | Pedido de dado por pessoa | Coordenação; encarregado |
| RS5 | Coleta de dado pessoal fora do inventário (inclusive logs) | M | M | Inventário antes de G2; minimização; revisão | Campo ou log novo | Encarregado |
| RS6 | Falha de conectividade ou energia perde registros | A | M | Operação desconectada; sincronização; cópia local | Registros faltantes | Equipe técnica |
| RS7 | Dependência de poucas pessoas; rotatividade | M | M | Treinamento de mais de uma pessoa; guia de uso | Ausência do ponto focal | Coordenação |
| RS8 | Divergência de pesagem inexplicada | M | M | Conferência humana; conciliação; calibrar balança | Divergência acima da meta | Responsável de qualidade |
| RS9 | Crescimento de escopo (câmera, ranking) | M | A | Regra de mudanças (§7.4); novo G1 | Pedido de nova função | Gerente |
| RS10 | Sem responsável de operação após o projeto | M | A | Condição C2 de G1; transição só com nome | Sem nome em G1 (semana 2) ou nome perdido até a semana 10 | Coordenação |

## 8. Consistência entre os cinco marcos e rastreabilidade ao guia

### 8.1 Tabela de consistência

**Tabela 18 — Objetivos, indicadores, prazos, custos, responsáveis e riscos nos cinco marcos.**

| Objetivo (termo) | Necessidade (marco 1) | Alternativa e entrega (marco 2) | Benefício e indicador (marco 3) | Prazo | Custo (Tabela 8) | Responsável | Risco |
| --- | --- | --- | --- | --- | --- | --- | --- |
| O1 registro em uso | N1, N4 | A2; E2, E3, E6 | B1: % registrados no mesmo dia | Operação nas semanas 8–10; medição na semana 11 | Desenvolvimento; equipamentos; treinamento | Ponto focal | RS6, RS7 |
| O2 conciliação | N2 | A2; E5 | B2: divergência explicada | Semana 11 | Desenvolvimento | Responsável de qualidade | RS8 |
| O3 painel compreendido | N3 | A2; E4, E6 | B3: % que explicam | Semana 11 | Desenvolvimento; treinamento | Coordenação | RS3 |
| O4 critérios de avanço e prontidão DSQ2 | N4 | A2; E7 | B4: critérios atendidos | G3, semana 11 | Gestão | Gerente; assembleia | RS9 |
| O5 privacidade antes do DSQ1 | N5 | A2; E1 | B5: fluxos com finalidade e base | G2, semana 5 | Privacidade | Encarregado | RS4, RS5 |
| O6 transição | N4 | A2; E7 | B1 a B5 sustentados | Semana 12 | Operação após o projeto | Coordenação | RS10 |

### 8.2 Rastreabilidade ao guia da P4A

**Tabela 19 — Rastreabilidade das decisões ao guia GPH.SIPA/RSRSR3-CC (P4A).**

| Decisão relevante | Regra do guia da P4A |
| --- | --- |
| Delimitar uma DSQ e usar gate para iniciar | Ficha D1; linhas 1 e 15 da matriz |
| Registro por turno e material, não por pessoa; exclusões no escopo | Ficha D3; linha 2 |
| Inventário e avaliação de impacto antes do tratamento de dados pessoais do DSQ1 | Fichas D2 e D4; linha 3; PV01–PV04 |
| Orçamento por configuração, com custo de privacidade e reserva | Ficha D5; linha 5 |
| Marcos = critérios de avanço | Ficha D5; linha 7 |
| Registro único de riscos, com dano à pessoa | Ficha D6; linha 11 |
| Comunicação simples e transparência | Ficha D7; linha 4 |
| Decisão humana sobre mudanças e recomendações | Ficha D8 e D9; linha 8 |
| Aquisição de equipamentos formalizada; sem dispensa de seleção de fornecedor | Linhas 6 e 16 (condição de dispensa não atendida) |
| Destino de dados na transição | Ficha D10; linha 10; PV08 |
| Plano único e enxuto | Linha 17 |

### 8.3 Pendências e incertezas

**Tabela 20 — Pendências e incertezas.**

| Pendência | Efeito | Ação |
| --- | --- | --- |
| Confirmar cooperativa-piloto, patrocinador e autorização (H1, H2) | Sem isso, o termo é só proposta | Conversa e assembleia |
| Obter linha de base (B1 a B3) | Metas ilustrativas não podem ser fixadas | Quatro semanas de observação |
| Cotar custos e fonte de recurso (H4) | Orçamento e G1 dependem | Cotação |
| Validar bases legais e RIPD com encarregado | Controles e G2 | Análise jurídica |
| Reconferir as regras citadas se a P3C ou o guia da P4A mudarem (códigos PV, ordem dos processos) | Regras citadas podem mudar | Revisão quando houver nova versão |
| Calibrar a sequência de 12 semanas e as notas e pesos do *business case* com a coordenação | Prazos, portões e a ordem das alternativas são hipóteses | Assembleia e linha de base |
| Revisão cruzada dos quatro integrantes | Coerência e autoria | Antes do envio |

## 9. Limites e conclusão

**Limites.** (i) Projeto hipotético; CH-1 é fictícia. (ii) Estimativas de prazo, esforço e metas são hipóteses sem base empírica. (iii) Sem custos, sem patrocinador, sem autorização e sem linha de base. (iv) Fatos sobre o R3 vêm de documentos do grupo, não de campo. (v) Bases legais e necessidade de RIPD exigem análise jurídica. (vi) A P3C é proposta acadêmica e o guia da P4A a aplica com lacunas declaradas (§3.3 da P4A). (vii) A comparação é qualitativa: a sensibilidade (Tabela 7) testa pesos, não notas; **A4 não foi pesquisada nem pontuada**, e a recomendação A2 só se sustenta perante A0–A3 até completar a diligência de §4.3.

**Conclusão.** Os cinco marcos descrevem **o mesmo projeto**: da necessidade de registro conferível (N1–N5), passam pela escolha de uma solução mínima (A2), pelos benefícios mensuráveis com plano para obter a linha de base (B1–B5), pelo termo de abertura proposto e pelo plano de gestão que aplica o guia. O projeto só deve começar se o portão G1 for atendido; nada aqui afirma que isso aconteceu.

<!-- AVISO-IA:INICIO (subseção final; apagar tudo entre os marcadores a remove) -->
### 9.1 Uso de inteligência artificial

Este trabalho usou duas ferramentas de IA generativa, conforme a Portaria CNPq nº 3.004/2026. O grupo responde pelo conteúdo; a IA não é autora nem fonte. A conferência final pelos quatro integrantes está pendente (§8.3).

**Tabela 21 — Declaração de uso de IA: ferramenta, versão, fase e finalidade.**

| Ferramenta e versão | Fase | Finalidade |
| --- | --- | --- |
| Claude Sonnet 5.5, via Claude Code (Anthropic) | Elaboração e revisão; revisão final em dezembro de 2026 | Redação de texto e tabelas a partir da P4A, da P3C e das descrições P2A e P2B; conferência de coerência entre os cinco marcos, de contagens e de referências cruzadas; geração dos arquivos LaTeX e PDF por scripts |
| OpenAI Codex (GPT-6) | Elaboração e revisão | Apoio à redação e à revisão do texto, das tabelas e do pôster |
| Apoio de IA à tradução | Tradução português → inglês | A versão em inglês do relatório, do pôster e das lições é tradução do texto em português feita com apoio de IA; a atualização desta revisão foi feita com Claude Sonnet 5.5 (Claude Code) |

CONSELHO NACIONAL DE DESENVOLVIMENTO CIENTÍFICO E TECNOLÓGICO (CNPq). *Portaria CNPq nº 3.004, de 16 de novembro de 2026*: institui diretrizes para o uso de modelos de Inteligência Artificial Generativa (IAG) e Inteligência Preditiva (IAP) na pesquisa científica apoiada pelo CNPq. Diário Oficial da União, Brasília, DF, seção 1, extra A, ed. 217-A, p. 1, 18 nov. 2026. Disponível em: <https://www.in.gov.br/web/dou/-/portaria-cnpq-n-3.004-de-16-de-novembro-de-2026-745254401>.
<!-- AVISO-IA:FIM -->

## 10. Relatório final do trabalho (formato PMBOK 6, item 4.7.3.3)

Este item segue o formato adaptado de Relatório Final do PMBOK 6, item 4.7.3.3 [11], o mesmo usado na P4A [2] e na P3C [10], com as oito categorias na ordem do formato. Ele resume o desempenho do **trabalho acadêmico de elaborar os cinco marcos**, tomado como o projeto relatado, e **não** afirma que o projeto DSQ1-Piloto foi executado, que benefícios foram realizados nem que o projeto real foi encerrado. Em cada categoria, **fato** é o que consta dos documentos, **estimativa** é julgamento do grupo e **benefício futuro** é hipótese a testar.

**Tabela 22 — Relatório final do trabalho: as oito categorias do formato.**

| Categoria do formato | Tratamento neste relatório | Onde |
| --- | --- | --- |
| **1. Descrição resumida do projeto ou fase** | *Fato:* elaboração de cinco marcos de início e planejamento para o projeto DSQ1-Piloto do R3: necessidades e lacunas, *business case* (cinco alternativas, recomendação, sensibilidade e portão G1), plano de gestão de benefícios (seis benefícios), termo de abertura (proposta não assinada) e plano de gestão (doze componentes, cronograma de 12 semanas com pré-requisitos dos portões, riscos e mudanças). | §3 a §7 |
| **2. Objetivos de escopo, critérios e evidência de conclusão** | *Escopo:* cadeia coerente de cinco marcos sobre um projeto delimitado. *Critério de conclusão:* seções 3 a 8 produzidas e Tabela 18 consistente com o cronograma. *Evidência (fato):* Tabelas 4 a 20. *Limite:* sem execução, sem autorização e sem dados de campo. | §2 a §8 |
| **3. Objetivos de qualidade, verificação e variações** | *Objetivos:* consistência entre objetivos, indicadores, prazos, custos, responsáveis e riscos; rastreabilidade ao guia; rótulos de condição. *Fato:* Tabela 18, §8.2 e Tabela 1. *Variações:* nenhuma em relação ao planejado para este trabalho; a recomendação A2 permanece provisória até a diligência sobre A4 (C7). *Pendente:* a conferência final dos números, das referências, da equivalência PT/EN e da coerência entre relatório, pôster e lições pelos autores; sem revisão externa. | §1, §4.2, §7.2, §8 |
| **4. Objetivos de custo e variações** | *Fato:* sem orçamento financeiro para este trabalho; esforço da equipe de elaboração não medido. *Estimativa:* custos do projeto hipotético **não estimados em valor**; esforço do projeto (13 a 16 pessoas-semana) como hipótese de ordem de grandeza, que não é custo deste trabalho. | §4.5 |
| **5. Validação do produto final** | *Fato:* documentos produzidos e conferidos entre si pela Tabela 18 e pela sequência de portões, a partir do guia da P4A. *Pendentes:* revisão cruzada entre os quatro integrantes; validação com cooperativa, encarregado de dados e gestor de projetos; teste em campo (não realizado). | §8.3 |
| **6. Cronograma e realização de benefícios** | *Fato:* elaborado em dezembro de 2026; data de entrega a confirmar no ambiente da disciplina. *Estimativa:* cronograma de 12 semanas do projeto hipotético (Tabela 15). *Benefício futuro:* B1 a B6 são **hipóteses**; nenhum foi realizado nem medido. | §5, §7.2 |
| **7. Necessidade que motivou o projeto** | A necessidade de explicitar os marcos iniciais de um projeto R3 recebeu resposta estruturada; a necessidade do R3 (N1 a N5) continua sem atendimento real. | §3 |
| **8. Riscos e questões encontrados e tratamento** | (i) Ausência de patrocinador, orçamento, medição e autorização: hipóteses rotuladas e termo não assinado. (ii) Risco de tratar hipótese como fato: rótulos e portão G1. (iii) Metas sem linha de base: ilustrativas, com plano para obtê-la. (iv) Recomendação baseada em notas ordinais: soma e sensibilidade (Tabela 7), declarada qualitativa; A4 não pesquisada, com diligência prevista em G1 (C7). (v) Pré-requisitos dos portões: G1 depende de cotação e lista preliminar de dados, e a operação em paralelo só começa com a ferramenta aceita (Tabelas 15 e 16). (vi) Formato do relatório final do PMBOK 8 *versus* PMBOK 6, item 4.7.3.3: adotado este último, conforme orientação do professor. (vii) Possíveis erros de número ou referência: conferência final proposta. | §1, §4.2, §7.2 |

## Referências

Numeradas na ordem de primeira citação.

[1] PMI — PROJECT MANAGEMENT INSTITUTE. *The Standard for Project Management and A Guide to the Project Management Body of Knowledge (PMBOK Guide)*. 8. ed. Newtown Square: PMI, 2025. Documento de acesso restrito, obtido mediante aquisição ou associação ao PMI.

[2] GRUPO RECICLAGEM 1 / PRIVACIDADE 2. *GPH.SIPA/RSRSR3-CC: guia de gestão de projetos sob medida para gêmeos digitais da Reciclagem 1 (R3, cooperativas de catadores), extensão aplicada ao PMBOK 8* (P4A). Brasília: PPCA/UnB, 2026. Entrega da disciplina GPTI.

[3] GRUPO RECICLAGEM 1 / PRIVACIDADE 2. *Gestão do gêmeo digital de reciclagem em cooperativas sob a ótica da privacidade (SIPA)* (P2A). Brasília: PPCA/UnB, 2026. Entrega da disciplina GPTI.

[4] GRUPO RECICLAGEM 1 / PRIVACIDADE 2. *Consolidação dos gêmeos digitais do sistema de resíduos sólidos: Mobilizador Digital, Reciclagem e Aterro* (P2B). Brasília: PPCA/UnB, 2026. Entrega da disciplina GPTI.

[5] GRUPO PRIVACIDADE 2. *Privacidade como domínio de desempenho proposto para o PMBOK 8* (P3A). Brasília: PPCA/UnB, 2026. Entrega da disciplina GPTI.

[6] GRUPO PRIVACIDADE 2. *PMBOK 8: princípios, áreas de foco, domínios e adaptação sob medida* (P3D). Brasília: PPCA/UnB, 2026. Entrega da disciplina GPTI.

[7] BRASIL. *Lei nº 13.709, de 14 de agosto de 2018*. Lei Geral de Proteção de Dados Pessoais (LGPD). Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm.

[8] GIEL, R.; DĄBROWSKA, A. Digital twin concept for manual waste sorting management. *Environment Protection Engineering*, v. 51, n. 1, p. 65-74, 2025. DOI: 10.37190/epe250104.

[9] BRASIL. *Decreto nº 11.413, de 13 de fevereiro de 2023* e *Decreto nº 11.414, de 13 de fevereiro de 2023*. Brasília, DF. Textos oficiais disponíveis em: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/decreto/d11413.htm; https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/decreto/d11414.htm.

[10] COORDENAÇÃO DA CONSOLIDAÇÃO P3C (SADAO MIZUNO, L., coord. geral). *GPH.SIPA: consolidação técnico-científica dos quatro domínios SIPA: relatório final em português* (P3C). Brasília: PPCA/UnB, 25 nov. 2026. Entrega da disciplina GPTI.

[11] PMI — PROJECT MANAGEMENT INSTITUTE. *A Guide to the Project Management Body of Knowledge (PMBOK Guide)*. 6. ed. Newtown Square: PMI, 2017. Item 4.7.3.3, *Final report*, adotado como formato do relatório final por orientação da disciplina.
