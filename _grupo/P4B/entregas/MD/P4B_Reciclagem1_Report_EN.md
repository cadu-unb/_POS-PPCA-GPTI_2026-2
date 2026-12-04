# Initial milestones of the Recycling 1 digital twin project: needs, *business case*, benefits, project charter, and management plan

**SIPA Group:** Privacy 2 · **Component:** Recycling 1 (R3) via waste picker cooperatives (RSRSR3-CC / DSRSR3-CC) · **Code:** 3p2 / 3R31  
**Members:** Filipe Alves de Sousa, Emanuel Brandão de Galvão Correia, Ruben Isaac Dias da Silva, and Carlos Eduardo da Silva Papa  
**Professors:** Dr. João Mello da Silva and Dr. Edison Ishikawa  
**Nature:** a chain of **initiation and planning** documents for a hypothetical project, guided by PMBOK 8 and by the tailored guide of P4A. It is not evidence that the digital twin was built, deployed, or validated, nor that the project was authorized.

## Abstract

This report sets out the initial milestones of a digital twin project for Recycling 1 (R3): **deploying the DSQ1 configuration — registration and visibility — in a pilot cooperative**. The five milestones form a coherent chain: *needs and gaps → business case → benefits management plan → project charter → project management plan*. The need stems from a shortcoming described for the component: in manual sorting, the cooperative generally knows only the total weight of the day, which prevents reacting to flow variability and makes it hard to substantiate masses. The *business case* identifies five alternatives, scores A0–A3 and provisionally recommends a simple registration tool, with disconnected operation and privacy by design; the comparison is qualitative and was subjected to a weight-sensitivity check; it also defines the conditions for deciding whether it is worth starting. The benefits management plan presents six benefits, with indicators, a baseline to be obtained, a responsible party, and a means of follow-up after delivery. The project charter and the management plan apply the rules of the P4A guide (ten decisions and three decision gates, with the PV01–PV08 Privacy processes of the P3C consolidation), in a 12-week sequence in which each gate has explicit prerequisites, and declare, at each point, what is fact from the course material, what is a hypothesis of the group, and what still needs to be obtained. There is no real sponsor, budget, measurement, or authorization: the charter is an **unsigned academic proposal**, and the estimates are working hypotheses. The final report (§10) follows the PMBOK 6 format, item 4.7.3.3, applied to the academic work of preparing the milestones.

**Keywords:** digital twin; recycling via cooperatives; *business case*; benefits management; project charter; project management plan; PMBOK 8; privacy.

## 1. Object, source, and method

**Central question.** What need justifies the chosen R3 project, what benefits should it produce, who authorizes it, and how will it be managed?

**What this report is and is not.** It is a set of **initiation and planning documents** for a delimited project. It does not report execution. According to PMBOK 8, the *business case* and the benefits management plan are **business documents**, developed before the start of the project and consulted after its end; they can feed the development of the project charter [1]. The project charter formally authorizes the project and gives the manager the authority to apply resources [1]. The project management plan describes how the project will be executed, monitored, controlled, and closed, and can be tailored to contain only the most relevant components [1].

**Sources.** (i) PMBOK 8 [1]. (ii) The P4A tailored guide for R3 digital twins [2], whose decision sheets D1–D10, gates G1–G3, and matrix of 17 tailoring choices this report applies. (iii) Component descriptions: P2A and P2B [3, 4]. (iv) The GPH.SIPA consolidation (P3C) [10], which the guide applies, and, as the origin of the Privacy processes, the P3A proposal and the PMBOK 8 synthesis of P3D [5, 6]. (v) For the format of the final report (§10), PMBOK 6, item 4.7.3.3 [11], as instructed by the professor. (vi) Standards and literature in the references.

**Basis: the P4A guide with P3C.** The P4A guide applies the GPH.SIPA consolidation (P3C, 25/11/2026) [10] and uses the Privacy processes **PV01–PV08, in the consolidated order**: PV01 identify data subjects, personal data, and flows; PV02 plan privacy management; PV03 assess threats and impacts; PV04 plan privacy requirements and controls; PV05 implement controls and handle incidents; PV06 manage transparency and data subject rights; PV07 monitor risks, compliance, and practices; PV08 close or transfer the processing of personal data. P3C is an academic proposal: we do not anticipate as an approved decision what is a proposal, and the cited rules must be rechecked if P3C or the guide changes. In the four-step PMBOK 8 tailoring process (1 select the initial approach; 2 tailor for the organization; 3 tailor for the project; 4 implement continuous improvement), the guide covers steps 1 and 2 and this P4B carries out **step 3, tailor for the project** (Table 3 of P4A [2]); no continuous improvement has been implemented.

**Table 1 — Condition labels used across the five milestones.**

| Label | Meaning | Treatment |
| --- | --- | --- |
| **[COURSE]** | Fact from the course material or from the P2A/P2B descriptions | Cited with source; not verified in the field |
| **[GUIDE]** | Rule or choice of the P4A guide (sheet D1–D10, matrix row, gate G1–G3) | Traced to the sheet |
| **[HYP]** | Hypothesis or provisional decision of the group, without empirical basis | Made explicit; to be validated |
| **[TO OBTAIN]** | Nonexistent data that the project must obtain (baseline, budget, acceptance) | With a plan to obtain it |
| **[PMI]** | Concept or requirement of PMBOK 8 | Official |

**Method.** (1) We delimited a single project before filling in the documents (§2). (2) We started from the need (§3) and, at each milestone, asked: what decision does this document support, what data does it require, which rule of the guide guides it? (3) Each milestone feeds the next: the need defines the alternatives of the *business case*; the recommended option and its benefits feed the benefits management plan; both feed the project charter; the charter guides the project management plan. (4) A consistency table (§8) checks objectives, indicators, deadlines, costs, responsible parties, and risks across the five milestones. Original English terms appear in italics; translations are working translations.

**Limits of the method.** No interview, measurement, or data from a real cooperative. Numerical values are hypotheses or illustrative targets, always labeled.

## 2. Project delimitation

### 2.1 Chosen project

> **DSQ1-Pilot project:** deploy the **DSQ1 configuration — registration and visibility** of the R3 digital twin in **one pilot cooperative** (the hypothetical cooperative **CH-1**, in the Federal District, the same as in the scenario of the P4A guide), with the cooperative's own operation at the end.

**Why DSQ1.** The DSQ1 configuration is at the first level of the chain (model → shadow) and has as its advancement criterion "complete and verified records for a period to be defined" [COURSE, P2B]. It is the data basis for the following configurations, has the lowest risk to the person (it uses no camera or biometrics), and is the one that best fits a cooperative with little resource slack [GUIDE, sheet D1: start only an increment that can be sustained].

**What the project delivers (high level).** A simple tool for recording incoming weighings, bale production, rejects, inventory and sales, with disconnected operation; a visibility dashboard for cooperative members; a reconciliation report for accountability and, where applicable, certification; training and a channel for questions; and the transition package to the cooperative's operation.

**In scope.** Aggregated registration and visibility; data inventory and privacy decision; training; transition; readiness assessment for DSQ2.

**Out of scope.** DSQ2 (camera on the conveyor belt), DSQ3 (cooperative network), agents A3 and A4, any individual monitoring of waste pickers, integration of resident data (DM), any ranking of people, and the daily operation of the shed. These parts enter only through a **new decision cycle (G1)** [GUIDE].

### 2.2 Delimitation hypotheses

**Table 2 — Delimitation hypotheses of the DSQ1-Pilot project (H1–H8).**

| ID | Hypothesis | Condition | How it is validated |
| --- | --- | --- | --- |
| H1 | There is a cooperative willing to be the pilot | [HYP] CH-1 is fictitious | Formal conversation with the coordination and assembly |
| H2 | The cooperative's coordination can sponsor and the assembly authorizes | [HYP] | Assembly minutes |
| H3 | The project team is from the university, part-time, with a focal point from the cooperative | [HYP] | Collaboration agreement |
| H4 | There is a minimum resource (own, partner, or call for proposals) for equipment and connectivity | [TO OBTAIN] | Quotation and source of resources |
| H5 | The cooperative already weighs incoming material and bales on a scale, with records on paper or in a spreadsheet | [HYP] based on the shortcoming described in [COURSE] | Observation in the shed |
| H6 | DSQ1 will not process images, biometrics, or per-person data beyond the minimum on operators | [GUIDE] scope decision | Preliminary list at G1; complete inventory (PV01) and G2 |
| H7 | The baseline period is four weeks and the parallel operation period is three weeks | [HYP] | Calibrate with the coordination |
| H8 | If identifiable personal data of cooperative members or operators are processed, the LGPD [7] applies; flows and legal bases still need verification | [HYP] as to the flows; legal rule [7] | Inventory, legal analysis and data protection officer (encarregado) |

## 3. Milestone document 1 — Needs and gaps

### 3.1 Current situation of R3 (facts from the course material)

- R3 brings together cooperatives that carry out selective collection (C1), sorting (T1), processing (T2), and marketing (C2); it generates work and income for waste pickers, diversion of waste from landfill, and return of materials to the chain [COURSE, P2B].
- In manual sorting, generally only the **total weight received in the day** is known; productivity can only be verified through the quantity sorted over several days, which prevents reacting quickly to flow variability [COURSE, P2B, from Giel and Dąbrowska [8]].
- There is loss of information at the handoffs: what arrives is known in aggregate; sorting output only appears in the weighing of bales; the sale is recorded on invoices, with no link to the composition of what came in [COURSE, P2B].
- Decree 11.413/2023 establishes certificates within reverse logistics systems and provides for actions primarily directed to waste pickers and cooperatives; Decree 11.414/2023 establishes the Pro-Waste Pickers Programme [9]. Traceable records are relevant to a cooperative that participates in certification or accounts for masses; CH-1's participation remains to be verified.
- The context scale of the DF: more than 53 thousand tonnes of dry waste collected in 2023; 42 contracts with 31 organizations and 1,004 waste pickers in 2024; annual contracted amounts from R$ 14 million to R$ 53 million between 2019 and 2023 [COURSE, P2B]. They serve as an order of magnitude, not as a description of CH-1.
- The R3 digital twin evolves through configurations; DSQ1 requires complete and verified records [COURSE, P2B].

### 3.2 Problem or opportunity

**Proposed problem.** The hypothetical CH-1 may lack a **sufficiently detailed, verifiable and visible record** of incoming material, production, rejects, inventory and sales. This may delay decisions, complicate accountability and limit the data basis needed to evolve the twin. The size of the gap must be verified at the cooperative.

**Opportunity.** A simple digital record, with privacy by design, can create the data basis for the following configurations and give visibility to the cooperative members themselves, without individual surveillance.

### 3.3 People affected

**Table 3 — People affected by the project and condition of each statement.**

| Party | How it is affected | Condition |
| --- | --- | --- |
| Cooperative members and waste pickers | Use the system and are data subjects; their income depends on income sharing and performance | [COURSE] |
| Coordination and assembly | Decide on changes; answer for the cooperative and for the data | [COURSE] |
| SLU | Contracts and receives accountability | [COURSE] |
| Buyers | Receive sales records | [COURSE] |
| Project team (university) | Deploys and supports | [HYP] |
| Data protection officer (encarregado) | Supports privacy decisions | [GUIDE] |
| Residents and DM | Outside the scope of DSQ1; future interface | [COURSE] |

### 3.4 Available evidence, limitations, and gaps

**Table 4 — Needs, gaps, and difference between current and desired situation.**

| ID | Need | Current situation (fact or hypothesis) | Desired situation | Gap | Evidence and limit |
| --- | --- | --- | --- | --- | --- |
| N1 | Know what comes in, goes out, and remains | Only the total weight of the day is known [COURSE] | Record by batch, material, and shift | Granularity and frequency | Shortcoming described in literature and P2B; not measured in CH-1 |
| N2 | Reconcile masses for accountability and possible certification | Sale recorded with no link to the incoming composition [COURSE] | Reconciliation by period of incoming material, bales, rejects, inventory changes and sales | Link between stages | Decree 11.413/2023 [9]; applicability and CH-1 data to verify |
| N3 | Transparency to the cooperative member | The dashboard does not exist [HYP] | The cooperative member sees what is recorded and the aggregated production | Visibility and trust | Transparency principle of P2B; no survey of cooperative members |
| N4 | Basis to evolve the twin | No complete records [HYP] | Records verified over a defined period | Data basis | DSQ1 advancement criterion [COURSE] |
| N5 | Protect data subjects without losing management | Preliminary data inventory from P2B [COURSE] | Validated inventory; controls per data item | Legal validation and with the cooperative | Legal bases are hypotheses [COURSE] |

### 3.5 Facts and assumptions

**Facts from the course material:** the shortcoming described for R3, legal context, context scale, DSQ1 advancement criterion and preliminary inventory. **Group assumptions:** CH-1's situation (H5), absence of a dashboard, participation in certification, existence of a pilot (H1–H3) and availability of resources (H4). Due diligence before G1 aims to **verify these assumptions** through observation and discussion; the project charter may be signed only after that.

### 3.6 How this milestone feeds the following ones

N1–N5 define the **alternatives** of the *business case* (§4), the **benefits** that need to be measured (§5), the **objectives** and initial risks of the charter (§6), and the baseline of the plan (§7).

## 4. Milestone document 2 — *Business case*

The *business case* is a documented study of economic feasibility and value, which serves as a basis for authorizing or not the following activities and may result in a **go or no-go** decision [1]. Here it answers: what alternatives exist to meet N1–N5, which do we recommend and why, and **is it worth starting?** (gate G1 of the guide [GUIDE, D1]).

### 4.1 Alternatives considered

**Table 5 — Alternatives to meet N1–N5.**

| ID | Alternative | Description | Condition |
| --- | --- | --- | --- |
| A0 | Do nothing | Keep weighing and records as they are | Comparison baseline |
| A1 | Improve the manual process | Standardize spreadsheet and notebook, with weekly data entry and verification in assembly; no new tool | [HYP] |
| A2 | **Minimal digital registration (DSQ1)** | Simple, offline tool for weighing, bales, inventory, and sales; aggregated dashboard for the cooperative member; reconciliation report; training and transition | [GUIDE] DSQ1 |
| A3 | Go straight to the instrumented shadow (DSQ2) | Include a camera on the conveyor belt and automatic estimation of composition already in the first deployment | [COURSE] DSQ2; requires a DPIA (RIPD) beforehand [COURSE, P2B] |
| A4 | Off-the-shelf third-party solution | Contract a commercial cooperative management system | [TO OBTAIN]; alternative identified, without product research, quotation, or fit assessment |

### 4.2 Criteria and comparison

The criteria follow from the needs (§3) and from the guide: adherence to N1–N5, risk to the person (privacy and the waste picker's income), cost and effort, time to the first benefit, the cooperative's capacity to sustain the solution, and readiness for the next configuration. A0, A1, and A3 correspond to the options the P4A scenario already considers (manual process, camera on the belt) and A2 to DSQ1, which P4A indicates as the candidate project (§8 of P4A [2]); A4 is added here and does not appear in P4A. The table uses an ordinal scale from **1 (weak) to 3 (strong)** and is a **judgment of the group**, not a measurement. A4 was identified but **not researched**: it remains unscored and outside the sums until a concrete product, demonstration, and quotation are available.

**Table 6 — Qualitative comparison of the alternatives (judgment of the group).**

| Criterion | A0 | A1 | A2 | A3 | A4 |
| --- | :-: | :-: | :-: | :-: | :-: |
| Adherence to needs N1–N5 | 1 | 2 | 3 | 3 | — |
| Low risk to the person | 3 | 3 | 3 | 1 | — |
| Low cost and effort | 3 | 3 | 2 | 1 | — |
| Time to the first benefit | 1 | 2 | 2 | 1 | — |
| Sustainability by the cooperative | 3 | 2 | 2 | 1 | — |
| Readiness for DSQ2 | 1 | 1 | 3 | 3 | — |

*Reading:* A0 does not meet the needs; A1 is cheap and simple, but keeps scattered manual records and weekly updates, insufficient for the intended daily visibility; A3 meets more, but concentrates greater risk to people (images) and cost, and anticipates the configuration that the guide conditions on a DPIA (RIPD). **A4 cannot be compared by score**: its functions, offline operation, total cost, support, portability, and data processing remain unverified. A2 balances fit, risk, cost and readiness **among A0–A3**, in the group's preliminary judgment.

**Sum and sensitivity.** For the **scored alternatives (A0–A3)**, the simple sum of the six scores (equal weights) gives A0 = 12, A1 = 13, **A2 = 15**, and A3 = 10. Since the weights were not calibrated with the cooperative, we repeated the sum with altered weights (Table 7). A2 stays ahead of the scored alternatives when the weight of "low risk to the person", "low cost and effort", or "sustainability by the cooperative" is doubled. A1 overtakes A2 when the weight of "low cost and effort" exceeds the weight of "adherence to needs" plus twice that of "readiness for DSQ2" (for example, cost with weight 4 and the others with weight 1). With adherence and readiness set to zero, A0 and A1 tie and exceed A2. The justification is **qualitative**: ordinal scores from the group's judgment, with no financial value (§4.4). **A4 is outside this sensitivity conclusion.** As an arithmetic reference, not an estimate of A4's scores, which are unknown: with equal weights, A4 would only tie A2 if it totaled 15 of the 18 possible points and would only exceed it with 16 or more, that is, with almost all maximum scores.

**Table 7 — Sum and sensitivity (judgment of the group).** *Sum of the scores in Table 6 multiplied by the weights; weight 1 unless indicated.*

| Weight scenario | A0 | A1 | A2 | A3 | A4 | First |
| --- | :-: | :-: | :-: | :-: | :-: | :-: |
| Equal weights | 12 | 13 | **15** | 10 | — | A2 |
| "Low risk to the person" ×2 | 15 | 16 | **18** | 11 | — | A2 |
| "Low cost and effort" ×2 | 15 | 16 | **17** | 11 | — | A2 |
| "Sustainability by the cooperative" ×2 | 15 | 15 | **17** | 11 | — | A2 |
| "Low cost and effort" ×4 (tipping point) | 21 | **22** | 21 | 13 | — | A1 |
| "Adherence" and "readiness" with weight 0 | 10 | 10 | 9 | 4 | — | A0 = A1 |

### 4.3 Recommended option and justification

**Provisional recommendation: A2, with A1 as a contingency alternative.** A2 has the highest sum **among A0–A3** with equal weights and in the three doubled-weight scenarios (Table 7); the order changes if cost has weight 4 or adherence and readiness are disregarded. **A4 remains open:** before gate G1, research at least one identified product, request a demonstration and implementation and operating cost quotations, verify N1–N5 functions, offline use, data export/portability, support, and data governance; then score it by the same criteria and recalculate the comparison. Without this diligence, A2's superiority to A4 **has not been demonstrated**. If G1 is not met (for example, C2, no operation owner, or C3, no minimum resource), A1 may be proposed to the cooperative as a process improvement without a new tool; its implementation also requires authorization.

**Link to the need.** A2 meets N1 and N2 with registration by batch, material and shift and with reconciliation; N3 with the aggregated dashboard; N4 with the data basis and DSQ1 advancement criteria; N5 with inventory, impact assessment and controls before DSQ1 personal data processing begins [GUIDE, sheets D2 and D4].

### 4.4 Expected value

The expected benefits are detailed in the benefits management plan (§5): record visibility (B1), mass traceability (B2), transparency to the cooperative member (B3), basis for DSQ2 (B4), and verifiable privacy (B5). The waste picker's income and landfill diversion (B6) are **future benefits**, not directly attributable to DSQ1; they enter as a direction, not as a project target. Financial value **was not estimated**; any calculation (for example, net present value) depends on cost and revenue data from CH-1 that do not exist [TO OBTAIN].

### 4.5 Estimated costs and effort

There is no approved budget or quotation. The cost structure below shows **what needs to be quoted**; the effort is an **order-of-magnitude hypothesis** of the group, to be calibrated.

**Table 8 — Cost and effort structure of the DSQ1-Pilot project.**

| Item | What it covers | Cost | Effort (group hypothesis) |
| --- | --- | --- | --- |
| Equipment | Connected scale or adaptation of the existing one; device for registration (tablet or cell phone); physical protection | [TO OBTAIN] quote | 1 person-week of specification and purchase |
| Connectivity and power | Disconnected operation; synchronization when a network is available | [TO OBTAIN] quote | Included in the installation |
| Development and configuration | Data model; registration tool; dashboard; reconciliation report | [TO OBTAIN] | 6 to 8 person-weeks |
| Training and communication | Training at the workstation; assemblies; user guide | [TO OBTAIN] | 2 person-weeks |
| Privacy | Inventory, impact assessment, targeted legal analysis | [TO OBTAIN] | 1 to 2 person-weeks |
| Project management | Coordination, gates, reports | [TO OBTAIN] | 3 person-weeks |
| Operation after the project | Maintenance, support, connectivity, data review | [TO OBTAIN] quote; **owner named before G1** | Continuous |

*Total hypothetical effort:* on the order of 13 to 16 person-weeks (sum of the efforts above), over 12 calendar weeks. It is not a validated estimate. **Adjustment rule** [GUIDE, sheet D5]: if the cost does not fit the available resource, the scope is reduced (simpler dashboard) before the deadline is extended; and the cost of operation after the project enters the decision from G1.

### 4.6 Risks, constraints, and assumptions of the *business case*

- **Risks:** pilot cooperative not confirmed (H1); insufficient resources (H4); low adoption by cooperative members; registration perceived as surveillance; connectivity failure; dependence on a few people.
- **Constraints:** LGPD; cooperative autonomy and assembly decision [COURSE]; productive inclusion of waste pickers as a project filter [COURSE]; limited resources.
- **Assumptions:** H1 to H8 (§2.2).

### 4.7 Criterion for deciding whether it is worth starting (gate G1)

The project is **worth starting** if all the conditions below are met; an answer of "I don't know" leads to the learning increment or to alternative A1 [GUIDE, sheet D1].

**Table 9 — Conditions C1–C7 of gate G1 (worth starting).**

| Condition | Question | Evidence |
| --- | --- | --- |
| C1 | Did the coordination or the assembly approve starting? | Minutes |
| C2 | Is there a person in the cooperative responsible for operating the registration after the project? | Name and acceptance |
| C3 | Is there a minimum resource for equipment and connectivity? | Quotation for the critical items and source (obtained in weeks 1–2) |
| C4 | Was need N1–N2 **verified** in CH-1? | Observation in the shed; baseline started |
| C5 | Do the planned data exclude images, biometrics, and individual data beyond the minimum? | Preliminary list of planned data (scope statement); the complete inventory (PV01) is a prerequisite of G2 |
| C6 | Is the residual risk to the person and to income acceptable with the controls planned at a high level (detailed and tested by G2)? | Record of risk accepted by the responsible party |
| C7 | Was A4 investigated before the recommendation was concluded? | Documented market search; demonstration and quotation for a comparable product with scores recalculated, or a documented reason why no comparable product was found |

The full sequence of gates and their prerequisites is in Table 16 (§7.2).

### 4.8 How this milestone feeds the following ones

Option A2, **provisional until C7 diligence**, and conditions C1–C7 feed the **project charter** (purpose, scope, approval criteria, initial risks); benefits B1–B5 feed the **benefits management plan**. If A4 exceeds A2, revise these documents before signature.
## 5. Milestone document 3 — Benefits management plan

The benefits management plan describes how and when the benefits will be delivered and the mechanisms for measuring them. Typical elements: target benefits, strategic alignment, realization timeframe, benefit owner, metrics, assumptions, and risks [1]. Data from the *business case* and the needs assessment feed the plan, which must remain aligned with the project charter and the management plan throughout the life cycle [1].

### 5.1 Strategic alignment

The project contributes to the function of R3 (recycling through cooperatives with productive inclusion), to the chain of digital twin configurations (DSQ1 as the basis for DSQ2 and DSQ3), and to the accountability and traceability required by the legal framework [COURSE, P2B]. In SIPA terms, it serves sustainability (diverted mass and income), innovation (DSQ1 readiness before DSQ2), privacy (inventory and controls), and business analysis (gate-based decisions) [GUIDE].

### 5.2 Benefits, indicators, and targets

Baselines **do not exist**: the first activity of the plan is to obtain them (§5.4). Targets are **illustrative**, to be calibrated with the assembly after the baseline. No benefit has been realized.

**Table 10 — Intended benefits, indicators, and owners.**

| ID | Benefit | Indicator (how to measure) | Baseline | Illustrative target | Measurement deadline | Owner for measuring and sustaining |
| --- | --- | --- | --- | --- | --- | --- |
| B1 | Visibility of what comes in, is produced, and goes out | % of batches and bales recorded on the same day; average recording delay | [TO OBTAIN] 4 weeks of observation of the current process | ≥ 90% on the same day | Measurement in week 11, after the parallel operation (weeks 8–10) | Cooperative focal point (measures); coordination (sustains) |
| B2 | Mass traceability | % of periods with documented reconciliation of incoming material, bales, rejects, inventory changes and sales | [TO OBTAIN] retroactive manual reconciliation of one period | Differences explained and recorded in ≥ 95% of periods | Week 11; monthly thereafter | Cooperative quality officer; project team at the start |
| B3 | Transparency to cooperative members | % of cooperative members who can explain what is recorded; open versus resolved questions | [TO OBTAIN] short survey before the dashboard | ≥ 80% explain; questions resolved at the next assembly | Week 11 and every quarter | Coordination; data protection officer (encarregado) (support) |
| B4 | Base ready for DSQ2 | DSQ1 advancement criteria met: complete records, checked over the defined period | Not applicable | All criteria met | Gate G3 (week 11) | Project manager; assembly (decides) |
| B5 | Verifiable privacy | % of flows with purpose and legal basis recorded before operating; punitive uses; data subject requests answered on time | Preliminary inventory from P2B [COURSE] | 100% of flows; zero punitive use; requests answered within the agreed deadline | Before G2; quarterly review | Data protection officer (encarregado) |
| B6 | Cooperative members' income and landfill diversion (**future benefit**) | Income per cooperative member; diverted mass | [TO OBTAIN] cooperative data | No target in DSQ1; direction to be monitored | After DSQ2/DSQ3 | Coordination; P3RD program |

### 5.3 Dependencies, assumptions, and risks of the benefits

**Table 11 — Dependencies, assumptions, and risks of the benefits.**

| Item | Description |
| --- | --- |
| Dependencies | Cooperative officer responsible for recording (C2); functional scale; adherence of cooperative members; agreement with the SLU on the report format |
| Assumptions | H1–H8; the baseline will be obtained in four weeks; recording will be done by shift and material, not by person |
| Risks to the benefits | Incomplete recording due to lack of routine; perception of surveillance; change of coordination; lack of maintenance after the project |

### 5.4 How to obtain the baseline

1. Observe, for four weeks, only existing aggregate operational totals (incoming material, bales, rejects, inventory and sales), without personal identifiers or changes to the current process (B1, B2). Verification before G1 is pre-project due diligence; continuation requires the cooperative's authorization.
2. Perform a retroactive manual reconciliation of one period to estimate differences (B2). Incoming material, bales and sales are not directly equal masses: rejects, inventory, losses, moisture and different periods must be recorded or explained.
3. Apply the short survey and discuss in the assembly what members know about the records **after G2**, with purpose, legal basis and controls defined (B3).
4. Confirm the inventory and legal bases with the data protection officer (encarregado) (B5).

### 5.5 How to monitor after delivery

**Table 12 — Follow-up of the benefits after delivery.**

| Mechanism | Frequency | Owner | Record |
| --- | --- | --- | --- |
| The cooperative's own dashboard (B1, B2) | Weekly | Focal point | Dashboard and monthly minutes |
| Formal reconciliation | Monthly | Quality officer | Reconciliation report |
| Survey and assembly (B3) | Quarterly | Coordination | Minutes |
| Privacy review (B5) | Quarterly and at every change of data, purpose, or supplier | Data protection officer (encarregado) | Review record |
| DSQ2 readiness assessment (B4) and review of B6 | At each decision on a new cycle | Assembly | Gate G1 record of the next cycle |

The benefits plan is reviewed whenever there is a new DSQ or new information, and it remains aligned with the project charter and the management plan [1].

### 5.6 How this milestone document feeds the following ones

B1–B5 become **measurable objectives** and **approval criteria** of the charter (§6) and **monitoring indicators** of the management plan (§7). The baseline is the first deliverable of the schedule.

## 6. Milestone document 4 — Project charter

The project charter is the document issued by the initiator or sponsor that **formally authorizes** the existence of the project and gives the manager the authority to apply resources; it must contain high-level information (purpose, measurable objectives and success criteria, high-level requirements, description, boundaries and main deliverables, overall risk, summary milestone schedule, stakeholders, approval requirements) [1, Table 4-1]. In adaptive approaches, it can be leaner [1]; in this project we adopt a short charter, of one to two pages of content, consistent with sheet D1 of the guide [GUIDE].

> **Document status: ACADEMIC PROPOSAL, UNSIGNED.** There was no real authorization. The approval fields are left blank and may be filled in only if the coordination or the assembly of a cooperative actually authorizes the project.

### 6.1 Project charter — DSQ1-Pilot project

**Table 13 — Project charter of the DSQ1-Pilot project (unsigned proposal).**

| Field | Content |
| --- | --- |
| **Title** | Implementation of the DSQ1 configuration (recording and visibility) of the R3 digital twin in a pilot cooperative |
| **Purpose** | To give the cooperative verifiable and visible recording of inbound, production, stock, and sales, with privacy by design, forming the data foundation of the digital twin [§3, §4] |
| **Measurable objectives** | **O1** digital recording in parallel operation at the cooperative in weeks 8–10, with ≥ 90% of batches and bales recorded on the same day, measured in week 11 (B1); **O2** reconciliation report issued, with differences explained in ≥ 95% of periods, by week 11 (B2); **O3** aggregated dashboard understood by ≥ 80% of the surveyed cooperative members, by week 11 (B3); **O4** DSQ1 advancement criteria met and readiness for DSQ2 assessed at gate G3 (B4); **O5** no new DSQ1 personal data processing before gate G2 and 100% of flows with validated purpose and legal basis before operation (B5); **O6** operation transferred to a named responsible person by week 12. **Illustrative** targets, to be calibrated after the baseline |
| **High-level requirements** | Disconnected operation; simple use in the shed; recording by batch, material, and shift, **not by person**; aggregated dashboard; reconciliation; audit trail; channel for questions and rights; productive inclusion preserved |
| **Description and boundaries** | Section 2.1: in scope, DSQ1; out of scope, DSQ2 and DSQ3, camera, biometrics, ranking, agents A3 and A4, integration with DM |
| **Main deliverables** | **E1** data inventory and privacy decision (PV01–PV04); **E2** data model and recording rules; **E3** offline recording tool; **E4** aggregated transparency dashboard; **E5** reconciliation report for accountability; **E6** training, user guide, and channel for questions; **E7** transition package, lessons, and DSQ2 readiness assessment |
| **Assumptions** | H1 to H8 (§2.2) |
| **Constraints** | LGPD; assembly decision; limited resources, not yet identified; hypothetical 12-week timeframe; productive inclusion |
| **Initial risks** | See Table 17 (RS1 to RS10). The five most relevant: unconfirmed cooperative (RS1), insufficient resources (RS2), perception of surveillance (RS3), punitive use of data (RS4), absence of a post-project owner (RS10) |
| **Summary milestone schedule** | M1 G1 (week 2); M2 preliminary integrated plan (week 4); M3 G2 and privacy controls approved (end of week 5); M4 data model validated in assembly (week 5); M5 tool accepted (end of week 7), followed by parallel operation in weeks 8–10; M6 G3 (week 11); M7 transition and closure (week 12). Hypothesis |
| **Budget** | **No pre-approved resources.** Cost structure in Table 8; values to be quoted [TO OBTAIN] |
| **Main stakeholders** | Cooperative members and waste pickers; coordination and assembly; focal point; SLU; buyers; data protection officer (encarregado); project team |
| **Proposed sponsor** | Coordination of the pilot cooperative, with authorization from the assembly (H2) |
| **Proposed project manager** | To be designated from the university team; the cooperative's **focal point** as counterpart (H3) |
| **Project approval criteria** | O1 to O6 met or with a deviation explained and accepted; gates G1, G2, and G3 recorded; operation owner named; data destination decided; what constitutes success and who declares it is the **assembly**, based on B1 to B5 |
| **Decision authority** | Gates G1, G2, and G3 and changes of purpose, data, or supplier: coordination or assembly. Minor schedule and task changes: project manager. Acceptance of residual privacy risk: coordination, with an opinion from the data protection officer (encarregado) |
| **Approval** | Sponsor: ________ Date: ____ · Manager: ________ Date: ____ · **[NOT OBTAINED]** |

### 6.2 Coherence with the previous milestone documents

The purpose and requirements come from needs N1–N5; the deliverables and the option, from the *business case* (A2 provisional until C7); the objectives and approval criteria, from benefits B1–B5; the conditions for signing the charter are conditions C1–C7 of gate G1. If a condition C is not met, the charter **must not be signed**.

## 7. Milestone document 5 — Project management plan

The plan describes how the project will be executed, monitored, controlled, and closed; it is a living document and can be adapted to contain only the most relevant components [1]. We follow the approach of the P4A guide: **hybrid by configuration**, with predictive planning of what is regulated or has a high cost of error (inventory, privacy, legal requirements, milestones) and incremental delivery of what depends on field learning (interface, training, calibration) [GUIDE, §4.2 of P4A]. Since the project is small, the scope and schedule plans are combined [GUIDE, row 17 of P4A], and each component below points to the guide rule that supports the decision.

### 7.1 Overview of components and guide rules

**Table 14 — Management plan components and the P4A guide rule that supports them.**

| Component | Main decision | Guide rule | Acceptance criterion | Owner | Pending item |
| --- | --- | --- | --- | --- | --- |
| Scope and requirements | Scope from §2.1 with a list of **exclusions** (no ranking, no individual surveillance, no camera); traceability and simplicity requirements | Sheet D3; rows 2 and 9 | Requirements prioritized and approved by the coordination; exclusions recorded | Manager; waste pickers; coordination | Validate requirements in a workshop in the shed |
| Schedule | Twelve weeks, milestones M1–M7, advancement criteria = gate conditions; prerequisites in Table 16 | Sheet D5; row 7 | Milestones with verifiable criterion | Manager | Calibrate weeks with the coordination |
| Costs | Budget by item (Table 8), reserve, and explicit privacy cost | Sheet D5; row 5 | Quotation and funding source verified at G1 (C3); budget approved before the tool work starts (week 5) | Manager; treasury | Quote and fix the funding source |
| Quality | Quality metrics and weighing reconciliation; discrepancy validated by a person | Sheet D8; row 9; principle 3QPD [PMI] | Completeness and discrepancy within target; quality report | Cooperative quality officer | Define targets after the baseline |
| Resources | Part-time university team; focal point; on-the-job training at the workstation; no resource depends on a single person | Sheets D5 and D8; rows 4 and 12 | Roles named; substitution plan | Manager; coordination | Name the people |
| Communications | Simple channels (assembly, dashboard in the shed, short message); transparency about what is recorded | Sheet D7; rows 4 and 6 | Cooperative members explain what is recorded | Manager; coordination | Define the assembly calendar |
| Risks | Single register (Table 17) with harm to the person and to income; triggers; review at each gate | Sheet D6; row 11 | Every high risk with a response and an owner | Manager; data protection officer (encarregado) | Calibrate the scale after the baseline |
| Stakeholders | Register including data subjects (cooperative members, operators); strategy for those outside the project (residents, via DM, **only as a future interface**) | Sheet D2; Table 31 of P4A | Register approved | Manager; data protection officer (encarregado) | Confirm who the data protection officer (encarregado) is |
| Procurement | Equipment purchase with documented quotations and acceptance; formalization proportionate to applicable obligations; data clauses in any third-party service | Row 6; row 16 does not waive the process because a purchase is planned | Quotation, acceptance and any required instrument; data clause | Manager | Identify suppliers and applicable rules |
| Changes | Rule in §7.4 | Sheet D9; rows 1 and 8 | Change decided and recorded | Coordination; manager | — |
| Benefits | Milestone document 3 plan incorporated; indicators B1–B5 monitored | Sheets D9 and D10 | Measurement within deadlines | Focal point; data protection officer (encarregado) | Obtain baseline |
| Privacy | PV01–PV08 applied; complete inventory (PV01) and impact assessment (PV03) before DSQ1 personal data processing starts at G2 | Sheets D2, D4, D8, and D10; Tables 29 to 31 of P4A | G2 recorded; controls with evidence | Data protection officer (encarregado); manager | Decide on DPIA (RIPD) (§7.3) |

### 7.2 Milestone and gate schedule

**Table 15 — Milestone schedule (12-week hypothesis).**

| Week | Main activities | Milestone or gate | Sheet |
| --- | --- | --- | --- |
| 1–2 | Pre-project due diligence authorized by the cooperative: verify H1–H5 and C1–C7; **quotation for the critical items**, funding source, and A4 research (§4.3); preliminary list of planned data (no images, biometrics, or individual data); start aggregate observation without personal data for the four-week baseline | **M1 · G1 worth starting** (end of week 2); charter signed only after G1 | D1 |
| 2–4 | Stakeholders and data subjects; **complete inventory (PV01)**; scope and requirements; integrated plans | **M2** preliminary integrated plan (week 4), subject to G2 | D2, D3, D5–D7 |
| 4–5 | Privacy plan (PV02); impact assessment and decision on DPIA (RIPD) (PV03); requirements and controls (PV04); validation of legal bases | **M3 · G2 may process DSQ1 personal data** (end of week 5) | D4 |
| 5 | Data model and recording rules validated in assembly | **M4** (week 5) | D3, D8 |
| 5–7 | Recording tool, dashboard, reconciliation, with fictitious data until G2; on-the-job training at the workstation; B3 survey after G2 | **M5** tool accepted (end of week 7) | D8 |
| 8–10 | Operation in parallel with the current process for three weeks, only with the accepted tool (M5) and G2 met; checking of records | — | D8, D9 |
| 11 | Measurement of B1–B5; DSQ2 readiness assessment | **M6 · G3 advance or repeat** | D9 |
| 12 | Transition to the cooperative; data destination; lessons; final report | **M7** closure | D10 |

**Table 16 — Sequence and prerequisites of the gates.**

| Gate | Week | Decides | Prerequisites | Evidence | If not met |
| --- | --- | --- | --- | --- | --- |
| G1 | End of 2 | Whether it is worth starting and whether the charter may be signed | Needs verified in CH-1 (milestone 1); *business case* with recommendation recalculated after A4 diligence (milestone 2); quotation for the critical items and source; preliminary list of planned data; operation owner; minutes | Conditions C1–C7 with the evidence of §4.7 | Charter not signed; repeat the due diligence or propose A1 (§4.3); no personal data processed |
| G2 | End of 5 | Whether the project may process DSQ1 personal data | G1 met; complete inventory (PV01, by week 4); privacy plan (PV02); impact assessment and decision on DPIA (RIPD) (PV03); requirements and controls (PV04); legal bases to be validated with the data protection officer (encarregado) | Record of the decision, inventory, plan, and controls with an owner | Tool only with fictitious data; revise scope or controls; parallel operation does not start |
| G3 | Week 11 | Advance to a new DSQ or repeat | M5 (tool accepted) and parallel operation (weeks 8–10) completed; baseline obtained | Measurement of B1–B5 against the baseline; residual risk accepted; no new purpose without assessment (§7.4) | Repeat the operation or adjust; close without advancing; a new purpose returns to sheet D4 and to a new G1 |

### 7.3 Privacy in the plan

The project's data inventory, as a hypothesis, includes: minimal identification data of the recording operators and the **audit trail** (which is, in itself, personal data of the operators); weighing and production records **by shift and material**, without identifying any person; sales to buyers; and contact data of the focal point. **There is no image, biometrics, or per-workstation data in DSQ1** (H6). The impact assessment (PV03) will decide whether a DPIA (RIPD) is warranted; the guide requires a DPIA (RIPD) before DSQ2 [GUIDE, sheet D4], and the project recommends, **as a precaution, recording the assessment and the decision even without a formal DPIA (RIPD)**. The dashboard shows **aggregates**; there is no ranking or punitive use; data subject requests are forwarded to the controller (the cooperative) through a defined channel. The destination of the data at closure is decided in D10 (PV08). The legal bases are **hypotheses to be validated with the data protection officer (encarregado)** [COURSE, P2B].

### 7.4 Change management

1. Every change request is recorded and classified.
2. If it **changes the purpose, the data collected, the direction of the flow, or the supplier**, or if it **includes camera, biometrics, ranking, or per-person data**, it returns to sheet D4 and requires a decision by the coordination or assembly **before** proceeding [GUIDE, sheet D9].
3. If it changes scope or timeframe without touching data, the coordination decides (if it affects a milestone) or the manager decides (if it affects a task).
4. Every change updates the plan and, where applicable, the charter and the benefits plan, keeping the three aligned [1].

### 7.5 Initial risks

**Table 17 — Initial risk register (probability and impact are the group's judgments: B low, M medium, A high).**

| ID | Risk | P | I | Response | Trigger | Owner |
| --- | --- | :-: | :-: | --- | --- | --- |
| RS1 | Pilot cooperative not confirmed or withdraws | M | A | Contingency: A1; consult another cooperative before G1 | No minutes by week 2 | Manager |
| RS2 | Insufficient minimum resources | M | A | Reduce scope (simple dashboard); seek a partner; do not extend the timeframe | Quotation > available resources | Manager; treasury |
| RS3 | Recording perceived as surveillance; resistance | M | A | Transparency; exclusions in scope; aggregated dashboard; assembly | Questions and refusals in assembly | Coordination |
| RS4 | Data used punitively or for ranking | B | A | Use rule and prohibition; human decision; audit | Request for per-person data | Coordination; data protection officer (encarregado) |
| RS5 | Collection of personal data outside the inventory (including logs) | M | M | Inventory before G2; minimization; review | New field or log | Data protection officer (encarregado) |
| RS6 | Connectivity or power failure loses records | A | M | Disconnected operation; synchronization; local copy | Missing records | Technical team |
| RS7 | Dependence on a few people; turnover | M | M | Training of more than one person; user guide | Absence of the focal point | Coordination |
| RS8 | Unexplained weighing discrepancy | M | M | Human checking; reconciliation; calibrate the scale | Discrepancy above target | Quality officer |
| RS9 | Scope growth (camera, ranking) | M | A | Change rule (§7.4); new G1 | Request for a new function | Manager |
| RS10 | No operation owner after the project | M | A | Condition C2 of G1; transition only with a name | No name at G1 (week 2) or name lost by week 10 | Coordination |
## 8. Consistency across the five milestones and traceability to the guide

### 8.1 Consistency table

**Table 18 — Objectives, indicators, deadlines, costs, owners, and risks across the five milestones.**

| Objective (term) | Need (milestone 1) | Alternative and deliverable (milestone 2) | Benefit and indicator (milestone 3) | Deadline | Cost (Table 8) | Owner | Risk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| O1 registration in use | N1, N4 | A2; E2, E3, E6 | B1: % registered on the same day | Operation in weeks 8–10; measurement in week 11 | Development; equipment; training | Focal point | RS6, RS7 |
| O2 reconciliation | N2 | A2; E5 | B2: divergence explained | Week 11 | Development | Quality lead | RS8 |
| O3 dashboard understood | N3 | A2; E4, E6 | B3: % who can explain it | Week 11 | Development; training | Coordination | RS3 |
| O4 progression criteria and DSQ2 readiness | N4 | A2; E7 | B4: criteria met | G3, week 11 | Management | Manager; assembly | RS9 |
| O5 privacy before DSQ1 processing | N5 | A2; E1 | B5: flows with purpose and legal basis | G2, week 5 | Privacy | Data protection officer (encarregado) | RS4, RS5 |
| O6 transition | N4 | A2; E7 | B1 to B5 sustained | Week 12 | Operation after the project | Coordination | RS10 |

### 8.2 Traceability to the P4A guide

**Table 19 — Traceability of decisions to the GPH.SIPA/RSRSR3-CC guide (P4A).**

| Relevant decision | P4A guide rule |
| --- | --- |
| Delimit one DSQ and use a gate to start | Sheet D1; rows 1 and 15 of the matrix |
| Record by shift and material, not by person; exclusions in the scope | Sheet D3; row 2 |
| Inventory and impact assessment before DSQ1 personal data processing | Sheets D2 and D4; row 3; PV01–PV04 |
| Budget by configuration, with privacy cost and reserve | Sheet D5; row 5 |
| Milestones = progression criteria | Sheet D5; row 7 |
| Single risk register, including harm to persons | Sheet D6; row 11 |
| Simple communication and transparency | Sheet D7; row 4 |
| Human decision on changes and recommendations | Sheets D8 and D9; row 8 |
| Equipment acquisition formalized; no waiver of supplier selection | Rows 6 and 16 (waiver condition not met) |
| Data destination at transition | Sheet D10; row 10; PV08 |
| Single, lean plan | Row 17 |

### 8.3 Open items and uncertainties

**Table 20 — Open items and uncertainties.**

| Open item | Effect | Action |
| --- | --- | --- |
| Confirm pilot cooperative, sponsor, and authorization (H1, H2) | Without this, the charter is only a proposal | Conversation and assembly |
| Obtain baseline (B1 to B3) | Illustrative targets cannot be fixed | Four weeks of observation |
| Obtain quotes for costs and funding source (H4) | Budget and G1 depend on it | Quotation |
| Validate legal bases and DPIA with the data protection officer (encarregado) | Controls and G2 | Legal analysis |
| Recheck the cited rules if P3C or the P4A guide changes (PV codes, process order) | Cited rules may change | Review when a new version exists |
| Calibrate the 12-week sequence and the scores and weights of the *business case* with the coordination | Deadlines, gates, and the order of the alternatives are hypotheses | Assembly and baseline |
| Cross-review by the four members | Coherence and authorship | Before submission |

## 9. Limits and conclusion

**Limits.** (i) Hypothetical project; CH-1 is fictitious. (ii) Estimates of schedule, effort, and targets are hypotheses without an empirical basis. (iii) No costs, no sponsor, no authorization, and no baseline. (iv) Facts about R3 come from group documents, not from fieldwork. (v) Legal bases and the need for a DPIA require legal analysis. (vi) P3C is an academic proposal and the P4A guide applies it with declared gaps (§3.3 of P4A). (vii) The comparison is qualitative: sensitivity (Table 7) tests weights, not scores; **A4 has not been researched or scored**, and the A2 recommendation only holds against A0–A3 until the diligence in §4.3 is completed.

**Conclusion.** The five milestones describe **the same project**: from the need for a verifiable record (N1–N5), through the choice of a minimal solution (A2), through measurable benefits with a plan to obtain the baseline (B1–B5), to the proposed project charter and the management plan that applies the guide. The project should begin only if gate G1 is met; nothing here asserts that this has happened.

<!-- AVISO-IA:INICIO (final subsection; deleting everything between the markers removes it) -->
### 9.1 Use of artificial intelligence

This work used two generative AI tools, in line with CNPq Ordinance No. 3,004/2026. The group remains responsible for the content; AI is neither an author nor a source. The final check by the four members is pending (§8.3).

**Table 21 — Declaration of AI use: tool, version, phase and purpose.**

| Tool and version | Phase | Purpose |
| --- | --- | --- |
| Claude Sonnet 5.5, via Claude Code (Anthropic) | Preparation and review; final review in December 2026 | Drafting text and tables from P4A, P3C, and the P2A and P2B descriptions; checking coherence across the five milestones, counts, and cross-references; generating the LaTeX and PDF files by scripts |
| OpenAI Codex (GPT-6) | Preparation and review | Support for drafting and reviewing the text, tables, and poster |
| AI support for translation | Translation Portuguese → English | The English version of the report, poster, and lessons is a translation of the Portuguese text made with AI support; the update of this revision was made with Claude Sonnet 5.5 (Claude Code) |

CONSELHO NACIONAL DE DESENVOLVIMENTO CIENTÍFICO E TECNOLÓGICO (CNPq). *Portaria CNPq nº 3.004, of 16 Nov. 2026*: establishes guidelines for the use of Generative Artificial Intelligence (GAI) and Predictive Artificial Intelligence (PAI) models in CNPq-supported scientific research. Diário Oficial da União, Brasília, DF, section 1, extra A, ed. 217-A, p. 1, 18 Nov. 2026. Available at: <https://www.in.gov.br/web/dou/-/portaria-cnpq-n-3.004-de-16-de-novembro-de-2026-745254401>.
<!-- AVISO-IA:FIM -->

## 10. Final report of the work (PMBOK 6 format, item 4.7.3.3)

This item follows the adapted format of the PMBOK 6 Final report, item 4.7.3.3 [11], the same used in P4A [2] and in P3C [10], with the eight categories in the order of the format. It summarizes the performance of the **academic work of preparing the five milestones**, taken as the project reported, and does **not** claim that the DSQ1-Pilot project was executed, that benefits were realized, or that the real project was closed. In each category, **fact** is what appears in the documents, **estimate** is the group's judgment, and **future benefit** is a hypothesis to be tested.

**Table 22 — Final report of the work: the eight categories of the format.**

| Category of the format | Treatment in this report | Where |
| --- | --- | --- |
| **1. Summary description of the project or phase** | *Fact:* preparation of five initiation and planning milestones for the R3 DSQ1-Pilot project: needs and gaps, *business case* (five alternatives, four scored, provisional recommendation, sensitivity, and gate G1), benefits management plan (six benefits), project charter (unsigned proposal), and management plan (twelve components, 12-week schedule with gate prerequisites, risks, and changes). | §3 to §7 |
| **2. Scope objectives, criteria, and completion evidence** | *Scope:* a coherent chain of five milestones on a delimited project. *Completion criterion:* sections 3 to 8 produced and Table 18 consistent with the schedule. *Evidence (fact):* Tables 4 to 20. *Limit:* no execution, no authorization, and no field data. | §2 to §8 |
| **3. Quality objectives, verification, and variances** | *Objectives:* consistency among objectives, indicators, deadlines, costs, owners, and risks; traceability to the guide; condition labels. *Fact:* Table 18, §8.2, and Table 1. *Variances:* none relative to what was planned for this work; the A2 recommendation remains provisional until the A4 due diligence (C7). *Pending:* the final check by the authors of numbers, references, PT/EN equivalence, and coherence among report, poster, and lessons; no external review. | §1, §4.2, §7.2, §8 |
| **4. Cost objectives and variances** | *Fact:* no financial budget for this work; the effort of the preparation team was not measured. *Estimate:* costs of the hypothetical project **not estimated in monetary terms**; project effort (13 to 16 person-weeks) as an order-of-magnitude hypothesis, which is not the cost of this work. | §4.5 |
| **5. Validation of the final product** | *Fact:* documents produced and checked against each other through Table 18 and the gate sequence, from the P4A guide. *Pending:* cross-review among the four members; validation with the cooperative, the data protection officer (encarregado), and a project manager; field test (not carried out). | §8.3 |
| **6. Schedule and benefits realization** | *Fact:* prepared in December 2026; submission date to be confirmed in the course environment. *Estimate:* 12-week schedule of the hypothetical project (Table 15). *Future benefit:* B1 to B6 are **hypotheses**; none was realized or measured. | §5, §7.2 |
| **7. Need that motivated the project** | The need to make the initial milestones of an R3 project explicit received a structured response; R3's own need (N1 to N5) remains unmet in practice. | §3 |
| **8. Risks and issues encountered and treatment** | (i) Absence of sponsor, budget, measurement, and authorization: labeled hypotheses and an unsigned charter. (ii) Risk of treating a hypothesis as fact: labels and gate G1. (iii) Targets without a baseline: illustrative, with a plan to obtain it. (iv) Recommendation based on ordinal scores: sum and sensitivity (Table 7), declared qualitative; A4 not researched, with due diligence planned at G1 (C7). (v) Gate prerequisites: G1 depends on a quotation and a preliminary data list, and parallel operation starts only with the accepted tool (Tables 15 and 16). (vi) PMBOK 8 *versus* PMBOK 6 final report format, item 4.7.3.3: the latter adopted, as the professor instructed. (vii) Possible errors in numbers or references: final check proposed. | §1, §4.2, §7.2 |

## References

Numbered in order of first citation.

[1] PMI — PROJECT MANAGEMENT INSTITUTE. *The Standard for Project Management and A Guide to the Project Management Body of Knowledge (PMBOK Guide)*. 8th ed. Newtown Square: PMI, 2025. Restricted-access document, obtained by purchase or PMI membership.

[2] GROUP RECICLAGEM 1 / PRIVACIDADE 2. *GPH.SIPA/RSRSR3-CC: tailored project management guide for Recycling 1 (R3) digital twins (waste picker cooperatives), extension applied to PMBOK 8* (*GPH.SIPA/RSRSR3-CC: guia de gestão de projetos sob medida para gêmeos digitais da Reciclagem 1 (R3, cooperativas de catadores), extensão aplicada ao PMBOK 8*) (P4A). Brasília: PPCA/UnB, 2026. Course deliverable, GPTI.

[3] GROUP RECICLAGEM 1 / PRIVACIDADE 2. *Management of the recycling digital twin in cooperatives from a privacy perspective (SIPA)* (*Gestão do gêmeo digital de reciclagem em cooperativas sob a ótica da privacidade (SIPA)*) (P2A). Brasília: PPCA/UnB, 2026. Course deliverable, GPTI.

[4] GROUP RECICLAGEM 1 / PRIVACIDADE 2. *Consolidation of the digital twins of the solid waste system: Digital Mobilizer, Recycling, and Landfill* (*Consolidação dos gêmeos digitais do sistema de resíduos sólidos: Mobilizador Digital, Reciclagem e Aterro*) (P2B). Brasília: PPCA/UnB, 2026. Course deliverable, GPTI.

[5] GROUP PRIVACIDADE 2. *Privacy as a proposed performance domain for PMBOK 8* (*Privacidade como domínio de desempenho proposto para o PMBOK 8*) (P3A). Brasília: PPCA/UnB, 2026. Course deliverable, GPTI.

[6] GROUP PRIVACIDADE 2. *PMBOK 8: principles, focus areas, domains, and tailoring* (*PMBOK 8: princípios, áreas de foco, domínios e adaptação sob medida*) (P3D). Brasília: PPCA/UnB, 2026. Course deliverable, GPTI.

[7] BRASIL. *Lei nº 13.709, de 14 de agosto de 2018* (Law No. 13,709 of 14 August 2018). Lei Geral de Proteção de Dados Pessoais (LGPD) (General Personal Data Protection Law). Available at: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm.

[8] GIEL, R.; DĄBROWSKA, A. Digital twin concept for manual waste sorting management. *Environment Protection Engineering*, v. 51, n. 1, p. 65-74, 2025. DOI: 10.37190/epe250104.

[9] BRASIL. *Decreto nº 11.413, de 13 de fevereiro de 2023* (Decree No. 11,413 of 13 February 2023) and *Decreto nº 11.414, de 13 de fevereiro de 2023* (Decree No. 11,414 of 13 February 2023). Brasília, DF. Official texts: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/decreto/d11413.htm; https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/decreto/d11414.htm.

[10] COORDENAÇÃO DA CONSOLIDAÇÃO P3C (SADAO MIZUNO, L., coord. geral). *GPH.SIPA: consolidação técnico-científica dos quatro domínios SIPA: relatório final em português* (*GPH.SIPA: technical-scientific consolidation of the four SIPA domains: final report in Portuguese*) (P3C). Brasília: PPCA/UnB, 25 Nov. 2026. Course deliverable, GPTI.

[11] PMI — PROJECT MANAGEMENT INSTITUTE. *A Guide to the Project Management Body of Knowledge (PMBOK Guide)*. 6th ed. Newtown Square: PMI, 2017. Item 4.7.3.3, *Final report*, adopted as the format of the final report as instructed by the course.
