# Early milestones of the Reciclagem 1 digital twin project: from the need to the management plan

**SIPA Privacy 2 Group · R3 Component (RSRSR3-CC / DSRSR3-CC) · Code 3p2 / 3R31**  
**Members:** Filipe Alves de Sousa, Emanuel Brandão de Galvão Correia, Ruben Isaac Dias da Silva and Carlos Eduardo da Silva Papa · **Professors:** Dr. João Mello da Silva and Dr. Edison Ishikawa · PPCA/UnB, IT Project Management

**Central idea:** a small, well-delimited project with decision gates: **deploy the DSQ1 configuration (recording and visibility) of the digital twin in a pilot cooperative**. Five chained documents, guided by PMBOK 8 and by the P4A guide, which applies the P3C consolidation [1, 2, 5]. **Academic proposal: there is no real sponsor, budget, measurement or authorization.**

## Figure P1 — The chain of the five milestones

<!-- Two-line layout: documents 1–3 on the top row; 4 below 3; 5 to the left of 4. Arrows lead from 1 to 5. G1 appears in the business case and precedes the signing of the charter; G2 and G3, in the plan. Blue = documents. Alt text: chain of five documents across two lines, with the three gates indicated in the cards. -->

```mermaid
flowchart LR
    N["1 Needs<br/>and gaps"] --> B["2 Business case<br/>G1: worth starting?"] --> P["3 Benefits<br/>plan"] --> T["4 Project<br/>charter<br/>(only after G1)"] --> G["5 Management plan<br/>G2 · G3"]
    classDef doc fill:#e8f1fa,stroke:#17365d,stroke-width:2px,color:#17365d
    class N,B,P,T,G doc
```

## 1. Need

In manual sorting as described for R3, generally only the **total weight of the day** is known; production appears when bales are weighed and sales are not linked to inputs [3]. Decree 11.413/2023 provides for reverse logistics certificates; Decree 11.414/2023 establishes the Pro-Waste Pickers Programme [4]. **Proposed gap:** a verifiable and visible record for accountability and possible certification. The pilot cooperative's situation is a **hypothesis** to be checked on site.

## 2. *Business case*: decision

| Alternative | Assessment |
| --- | --- |
| A0 do nothing | Does not meet the needs |
| A1 improve the manual process | Simple, with scattered data; **contingency subject to authorization** |
| **A2 minimal digital record (DSQ1)** | **Recommended:** balances fit, risk, cost and readiness |
| A3 camera on the conveyor belt (DSQ2) from the start | Higher risk to the person and higher cost; requires a DPIA (RIPD) first |
| A4 third-party solution | Not researched or scored; assess before G1 |

**Ordinal sum (equal weights, A0–A3 only):** A2 = 15; A1 = 13; A0 = 12; A3 = 10. A2 stays ahead if the weight of risk, cost or sustainability is doubled; A1 leads if cost has weight 4. **A4 requires research, demonstration and quotation before the decision; A2 has not been compared against it.** Qualitative justification, no financial value.

**Worth starting (G1)** if: the assembly approved · someone is responsible for the operation after the project · there is a minimum of resources (quotation and source) · the need was verified at the cooperative · planned data with no images or individual data beyond the minimum for operators (preliminary list; complete inventory before G2) · residual risk accepted · **A4 researched or no comparable solution documented**.

## 3. Benefits (illustrative targets, to be calibrated with the baseline)

| Benefit | Indicator | Owner |
| --- | --- | --- |
| B1 visibility | ≥ 90% of lots and bales recorded on the same day | Focal point |
| B2 traceability | Reconciliation explained, including rejects and inventory | Cooperative quality |
| B3 transparency | ≥ 80% of cooperative members explain what is recorded | Coordination |

## Indicators and follow-up

| Benefit | Indicator | Owner |
| --- | --- | --- |
| B4 basis for DSQ2 | Advancement criteria met | Manager; assembly |
| B5 privacy | 100% of flows with purpose and legal basis before operating; zero punitive use | Data protection officer (encarregado) |
| B6 income and landfill diversion | **Future benefit**; no target in DSQ1 | Coordination |

**Baseline to be obtained:** four weeks of observation of aggregate totals without personal identifiers; member survey only after G2. After delivery: weekly dashboard, monthly reconciliation, quarterly survey and privacy review.

## 4. Project charter (**unsigned** proposal)

**Purpose:** to give the cooperative a verifiable and visible record, with privacy by design. **Deliverables:** inventory and privacy decision · data model · offline recording tool · aggregate dashboard · reconciliation report · training · transition. **Out of scope:** camera, biometrics, ranking, individual monitoring, A3/A4 agents, integration with residents. **Proposed sponsor:** cooperative coordination, together with the assembly. **Approval: NOT OBTAINED.**

## 5. Management plan: three gates in 12 weeks (hypothesis)

| Week | Milestone |
| --- | --- |
| 2 | **G1** worth starting (quotation and preliminary data list); the charter is signed only afterwards |
| 5 | **G2** may process DSQ1 personal data (complete inventory PV01, impact assessment PV03, controls PV04); data model validated in assembly |
| 5–7 | Tool, dashboard and training; **tool accepted** at the end of week 7 |
| 8–10 | Operation in parallel with the current process (three weeks) |
| 11 | **G3** advance or repeat; measure B1–B5 |
| 12 | Transition and fate of the data |

**P4A guide rules:** recording by shift and material, **not by person**; human decision on changes; any request for a camera, ranking or new data goes back to privacy planning (PV02–PV04); budget with privacy cost; lean plan.

**Main risks:** unconfirmed cooperative · insufficient resources · perception of surveillance · punitive use of data · no one responsible after the project.

## 6. Limits

Hypothetical project (fictitious cooperative CH-1); deadlines, effort and targets are hypotheses; no costs or baseline; P3C is an academic proposal, applied by the P4A guide with declared gaps; legal bases to be validated with the data protection officer (encarregado).

**References:** [1] PMI. *PMBOK Guide*, 8th ed., 2025. [2] Grupo Reciclagem 1 / Privacidade 2. P4A, 2026. [3] Grupo Reciclagem 1 / Privacidade 2. P2B, 2026. [4] Brasil. Decretos 11.413 and 11.414, 2023. [5] Coordenação da consolidação P3C. GPH.SIPA, 25 Nov. 2026.

<!-- AVISO-IA:INICIO -->
*AI use: Claude Sonnet 5.5 and OpenAI Codex (GPT-6) supported the preparation and review of this deliverable; the group is responsible for its content (CNPq, 2026).*
<!-- AVISO-IA:FIM -->
