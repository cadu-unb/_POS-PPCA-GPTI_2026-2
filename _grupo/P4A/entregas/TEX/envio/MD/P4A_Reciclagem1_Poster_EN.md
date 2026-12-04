# GPH.SIPA/RSRSR3-CC: tailored guide for Reciclagem 1 digital twin projects (waste picker cooperatives)

**SIPA Privacy 2 Group · Component R3 (RSRSR3-CC / DSRSR3-CC) · Code 3p2 / 3R31**  
**Members:** Filipe Alves de Sousa, Emanuel Brandão de Galvão Correia, Ruben Isaac Dias da Silva and Carlos Eduardo da Silva Papa · **Professors:** Dr. João Mello da Silva and Dr. Edison Ishikawa · PPCA/UnB, IT Project Management

**Central idea:** PMBOK 8 provides the management structure; R3 demands choices of its own. This guide shows **what to adopt, adjust, blend or add** in cooperative digital twin projects, with an owner and evidence [1].

## 1. The problem

In manual sorting, the cooperative usually knows only the total weight of the day; reacting to flow variability is difficult. The digital twin helps, but it brings data on cooperative members, images and information feedback per route. The waste pickers are **users and decision-makers**, not targets of surveillance [2, 3].

## 2. How the guide was built

PMBOK 8 (7 domains, 40 processes, 6 principles, 5 focus areas, *tailoring*) **+** GPH.SIPA consolidation (P3C [5]: 23 processes, among them **PV01–PV08**). Four steps of the PMBOK 8 tailoring process: **1** initial approach (hybrid per DSQ) · **2** tailor for the organization (17 choices; P3C with a non-redundancy test) · **3** tailor for the project (ten decisions, three gates) · **4** continuous improvement (review and triggers). Labels: **[PMI]** official · **[P3C]** consolidated academic proposal · **[ADAPT]** guide choice.

**PMBOK extension** (four P3A prescriptions [7], distinct from *tailoring*): need · development criteria · publication and format · development and maintenance. **The guide as a system (FSPC):** guide decisions · 4 concentrations, 11 domains, matrix, cards and gates · delimit, tailor, plan, execute, monitor, close, learn · PMBOK 8, P3C, cooperative, SRS, LGPD. **PISO** reads value: demand (D1–D2) → industrialization (D3–D7) → solution (D8–D9) → offer (D10). The cooperative is a learning and teaching organization; the guide regulates the *project* level (operation, project, programme, portfolio).

## Figure P1 — From R3 characteristics to decisions

<!-- Future layout: three columns. Left: six R3 characteristics (self-management; productive inclusion; personal data; low digital maturity; multi-organizational network; evolution through DSQ configurations). Center: turquoise "tailoring" card: add · modify · remove · blend · align. Right: D1–D10 band with three diamonds G1, G2, G3. Dark blue = PMBOK 8; turquoise = guide adaptation. Alternative text: R3 characteristics filtered by tailoring result in ten decisions with three gates. -->

```mermaid
flowchart LR
    C["R3 characteristics<br/>self-management · productive inclusion<br/>personal data · network · DSQ"] --> T(("TAILORING<br/>A · M · R · B · L"))
    T --> D["10 decisions D1–D10<br/>G1 start · G2 personal data/camera · G3 advance"]
    classDef core fill:#c8f0ec,stroke:#087f8c,stroke-width:3px,color:#064f57
    classDef el fill:#e8f1fa,stroke:#17365d,stroke-width:2px,color:#17365d
    class T core
    class C,D el
```

## 3. Three choices that define the "tailoring"

| R3 characteristic | Guide choice | Practice | Evidence |
| --- | --- | --- | --- |
| The assembly decides; the data belong to the cooperative | Human decision at gates; AI agents **recommend, not command** | *Initiate Project or Phase*; *Assess and Implement Changes* [PMI] | Gate record; audit trail |
| Productive inclusion is a project filter | Scope with exclusions: **no ranking and no individual surveillance** | *Define Scope* [PMI] | List of exclusions; acceptance criteria |
| Images and production data are a risk to the person | **DPIA (RIPD) before the camera** (DSQ2); aggregation per workstation; local processing | PV01–PV08 [P3C] | Inventory; DPIA; controls plan |

## Figure P2 — The ten decisions and the gates

```mermaid
flowchart LR
    IN["IN · D1–D2<br/>initiate and identify"] --> G1{{"G1 worth starting?"}}
    G1 --> PL["PL · D3–D7<br/>plan"]
    PL --> G2{{"G2 data or camera?"}}
    G2 --> EX["EX · D8<br/>execute"]
    EX --> MC["MC · D9<br/>monitor and change"]
    MC --> G3{{"G3 advance?"}}
    G3 --> CL["CL · D10<br/>transition and close"]
    MC -. replan .-> PL
```

Each decision has a sheet: objective, when, owner, inputs, actions, outputs, criterion and reason for the adaptation. Relevant changes return to planning. **17 adaptation choices** cover the five PMBOK 8 operations.

## 4. SIPA in R3

**S** landfill diversion and income indicators in the acceptance criterion (SU03/SU04) · **I** technological readiness per DSQ (camera < record; I03/I04) · **P** processes PV01–PV08, inventory, DPIA · **A** gates with risk and benefit criterion (A01–A04, dispensable if the native records suffice). Privacy has the eight P3C processes; S, I and A enter as selective complements, under the non-redundancy test [5].

## 5. Worked example (hypothetical scenario)

The fictitious cooperative CH-1 assesses moving from record (DSQ1) to **instrumented shadow mode with camera (DSQ2)**. The guide asks for: G1 with a manual sampling alternative → image inventory → scope without ranking → **DPIA and controls (G2)** → budget with privacy cost → risks with triggers → transparency dashboard → the agent's recommendation becomes an order only with approval → G3 → fate of the images. **There is no real deployment.**

## 6. What comes next

The DSQ2 example shows why **DSQ1 (recording and visibility)** should be assessed first as a candidate project in a pilot cooperative. The next deliverable sets out the need, *business case*, benefits, project charter and management plan.

**Limits:** documentary guide; not applied in the field; the P3C is an academic proposal, with Business Analysis provisional; report in the PMBOK 6 format, item 4.7.3.3; legal bases and the legal requirement for a DPIA (RIPD) depend on the case; the guide requires a DPIA (RIPD) for DSQ2 with a camera; not an official PMI extension.

**References:** [1] PMI. *PMBOK Guide*, 8th ed., 2025. [2] Reciclagem 1 / Privacy 2 Group. P2A, 2026. [3] Reciclagem 1 / Privacy 2 Group. P2B, 2026. [4] College of Privacy. P3B, 2026. [5] P3C Coordination. GPH.SIPA, 2026. [6] PMI. *PMBOK Guide*, 6th ed., 2017. [7] Privacy 2 Group. P3A, 2026.

<!-- AVISO-IA:INICIO -->
*AI use: Claude Sonnet 5.5 and OpenAI Codex (GPT-6) supported the preparation and review of this deliverable; the group is responsible for its content (CNPq, 2026).*
<!-- AVISO-IA:FIM -->
