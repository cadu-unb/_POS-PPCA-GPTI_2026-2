# Marcos iniciais do projeto de gêmeo digital da Reciclagem 1: da necessidade ao plano de gestão

**Grupo SIPA Privacidade 2 · Componente R3 (RSRSR3-CC / DSRSR3-CC) · Código 3p2 / 3R31**  
**Integrantes:** Filipe Alves de Sousa, Emanuel Brandão de Galvão Correia, Ruben Isaac Dias da Silva e Carlos Eduardo da Silva Papa · **Professores:** Dr. João Mello da Silva e Dr. Edison Ishikawa · PPCA/UnB, Gestão de Projetos de TI

**Ideia central:** um projeto pequeno, bem delimitado e com portões de decisão: **implantar a configuração DSQ1 (registro e visibilidade) do gêmeo digital em uma cooperativa-piloto**. Cinco documentos encadeados, orientados pelo PMBOK 8 e pelo guia da P4A, que aplica a consolidação P3C [1, 2, 5]. **Proposta acadêmica: não há patrocinador, orçamento, medição nem autorização reais.**

## Figura P1 — A cadeia dos cinco marcos

<!-- Composição em duas linhas: documentos 1–3 na linha superior; 4 abaixo do 3; 5 à esquerda do 4. As setas conduzem de 1 a 5. G1 aparece no business case e precede a assinatura do termo; G2 e G3, no plano. Azul = documentos. Texto alternativo: cadeia de cinco documentos em duas linhas, com os três portões indicados nos cartões. -->

```mermaid
flowchart LR
    N["1 Necessidades<br/>e lacunas"] --> B["2 Business case<br/>G1: vale iniciar?"] --> P["3 Plano de<br/>benefícios"] --> T["4 Termo de<br/>abertura<br/>(só após G1)"] --> G["5 Plano de gestão<br/>G2 · G3"]
    classDef doc fill:#e8f1fa,stroke:#17365d,stroke-width:2px,color:#17365d
    class N,B,P,T,G doc
```

## 1. Necessidade

Na triagem manual descrita para o R3, conhece-se em geral só o **peso total do dia**; a produção aparece ao pesar fardos e a venda não se liga ao que entrou [3]. O Decreto 11.413/2023 prevê certificados de logística reversa; o 11.414/2023 institui o Programa Pró-Catadoras e Pró-Catadores [4]. **Lacuna proposta:** registro conferível e visível para prestação de contas e eventual certificação. A situação da cooperativa-piloto é **hipótese** a confirmar no galpão.

## 2. *Business case*: decisão

| Alternativa | Leitura |
| --- | --- |
| A0 não fazer | Não atende às necessidades |
| A1 melhorar o processo manual | Simples, com dados dispersos; **contingência sujeita a autorização** |
| **A2 registro digital mínimo (DSQ1)** | **Recomendada:** equilibra aderência, risco, custo e prontidão |
| A3 câmera na esteira (DSQ2) já de início | Maior risco à pessoa e custo; exige RIPD antes |
| A4 solução de terceiros | Não pesquisada nem pontuada; avaliar antes de G1 |

**Soma ordinal (pesos iguais, só A0–A3):** A2 = 15; A1 = 13; A0 = 12; A3 = 10. A2 segue à frente se o peso de risco, custo ou sustentabilidade for dobrado; A1 passa se custo tiver peso 4. **A4 exige pesquisa, demonstração e cotação antes da decisão; A2 não foi comparada a ela.** Justificativa qualitativa, sem valor financeiro.

**Vale iniciar (G1)** se: assembleia aprovou · há responsável pela operação após o projeto · há recurso mínimo (cotação e fonte) · necessidade verificada na cooperativa · dados previstos sem imagem nem dado individual além do mínimo para operadores (lista preliminar; inventário completo antes de G2) · risco residual aceito · **A4 pesquisada ou ausência de solução comparável justificada**.

## 3. Benefícios (metas ilustrativas, a calibrar com a linha de base)

| Benefício | Indicador | Responsável |
| --- | --- | --- |
| B1 visibilidade | ≥ 90% dos lotes e fardos registrados no mesmo dia | Ponto focal |
| B2 rastreabilidade | Conciliação explicada, incluindo rejeitos e estoques | Qualidade da cooperativa |
| B3 transparência | ≥ 80% dos cooperados explicam o que é registrado | Coordenação |

## Indicadores e acompanhamento

| Benefício | Indicador | Responsável |
| --- | --- | --- |
| B4 base para a DSQ2 | Critérios de avanço atendidos | Gerente; assembleia |
| B5 privacidade | 100% dos fluxos com finalidade e base antes de operar; zero uso punitivo | Encarregado de dados |
| B6 renda e desvio de aterro | **Benefício futuro**; sem meta na DSQ1 | Coordenação |

**Linha de base a obter:** quatro semanas de observação de totais agregados, sem identificadores pessoais; pesquisa com cooperados só após G2. Depois da entrega: painel semanal, conciliação mensal, pesquisa e revisão de privacidade trimestrais.

## 4. Termo de abertura (proposta **não assinada**)

**Propósito:** dar à cooperativa registro conferível e visível, com privacidade desde o desenho. **Entregas:** inventário e decisão de privacidade · modelo de dados · ferramenta de registro offline · painel agregado · relatório de conciliação · treinamento · transição. **Fora do escopo:** câmera, biometria, ranking, monitoramento individual, agentes A3/A4, integração com moradores. **Patrocinador proposto:** coordenação da cooperativa, com a assembleia. **Aprovação: NÃO OBTIDA.**

## 5. Plano de gestão: três portões em 12 semanas (hipótese)

| Semana | Marco |
| --- | --- |
| 2 | **G1** vale iniciar (cotação e lista preliminar de dados); o termo só é assinado depois |
| 5 | **G2** pode tratar dados pessoais do DSQ1 (inventário completo PV01, avaliação de impacto PV03, controles PV04); modelo de dados validado em assembleia |
| 5–7 | Ferramenta, painel e treinamento; **ferramenta aceita** ao fim da semana 7 |
| 8–10 | Operação em paralelo ao processo atual (três semanas) |
| 11 | **G3** avançar ou repetir; medir B1–B5 |
| 12 | Transição e destino dos dados |

**Regras do guia da P4A:** registro por turno e material, **não por pessoa**; decisão humana sobre mudanças; qualquer pedido de câmera, ranking ou novo dado volta ao planejamento de privacidade (PV02–PV04); orçamento com custo de privacidade; plano enxuto.

**Riscos principais:** cooperativa não confirmada · recurso insuficiente · percepção de vigilância · uso punitivo dos dados · ausência de responsável após o projeto.

## 6. Limites

Projeto hipotético (cooperativa CH-1 fictícia); prazos, esforço e metas são hipóteses; sem custos nem linha de base; a P3C é proposta acadêmica, aplicada pelo guia da P4A com lacunas declaradas; bases legais a validar com o encarregado de dados.

**Referências:** [1] PMI. *PMBOK Guide*, 8. ed., 2025. [2] Grupo Reciclagem 1 / Privacidade 2. P4A, 2026. [3] Grupo Reciclagem 1 / Privacidade 2. P2B, 2026. [4] Brasil. Decretos 11.413 e 11.414, 2023. [5] Coordenação da consolidação P3C. GPH.SIPA, 25 nov. 2026.

<!-- AVISO-IA:INICIO -->
*Uso de IA: Claude Sonnet 5.5 e OpenAI Codex (GPT-6) apoiaram a elaboração e a revisão desta entrega; o grupo é responsável pelo conteúdo (CNPq, 2026).*
<!-- AVISO-IA:FIM -->
