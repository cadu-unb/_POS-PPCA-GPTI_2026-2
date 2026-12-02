# Tailored guide for Reciclagem 1 digital twin projects (waste picker cooperatives)

**SIPA Privacy 2 Group · Component R3 (RSRSR3-CC / DSRSR3-CC) · Code 3p2 / 3R31**  
**Members:** Filipe Alves de Sousa, Emanuel Brandão de Galvão Correia, Ruben Isaac Dias da Silva and Carlos Eduardo da Silva Papa · **Professors:** Dr. João Mello da Silva and Dr. Edison Ishikawa · PPCA/UnB, IT Project Management

**Central idea:** PMBOK 8 provides the management structure; R3 demands choices of its own. This guide shows **what to adopt, adjust, blend or add** in cooperative digital twin projects, with an owner and evidence [1].

## 1. The problem

In manual sorting, the cooperative usually knows only the total weight of the day; reacting to flow variability is difficult. The digital twin helps, but it brings data on cooperative members, images and information feedback per route. The waste pickers are **users and decision-makers**, not targets of surveillance [2, 3].

## 2. How the guide was built

PMBOK 8 (7 domains, 40 processes, 6 principles, 5 focus areas, *tailoring*) **+** SIPA lens. The GPH.SIPA consolidation (P3C) was **not available**: we used a working base with condition labels: **[PMI]** official · **[P3A]** Privacy processes proposed by the group (P1–P8) · **[LENS]** S, I and A as criteria · **[ADAPT]** guide choice.

## Figure P1 — From R3 characteristics to decisions

<!-- Future layout: three columns. Left: six R3 characteristics (self-management; productive inclusion; personal data; low digital maturity; multi-organizational network; evolution through DSQ configurations). Center: turquoise "tailoring" card: add · modify · remove · blend · align. Right: D1–D10 band with three diamonds G1, G2, G3. Dark blue = PMBOK 8; turquoise = guide adaptation. Alternative text: R3 characteristics filtered by tailoring result in ten decisions with three gates. -->

```mermaid
flowchart LR
    C["R3 characteristics<br/>self-management · productive inclusion<br/>personal data · network · DSQ"] --> T(("TAILORING<br/>A · M · R · B · L"))
    T --> D["10 decisions D1–D10<br/>G1 worth starting · G2 may collect · G3 advance"]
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
| Images and production data are a risk to the person | **DPIA (RIPD) before the camera** (DSQ2); aggregation per workstation; local processing | P1–P8 [P3A] | Inventory; DPIA; controls plan |

## Figure P2 — The ten decisions and the gates

```mermaid
flowchart LR
    IN["IN · D1 delimit and decide<br/>D2 stakeholders and data subjects"] --> G1{{"G1 worth starting?"}}
    G1 --> PL["PL · D3 scope · D4 privacy and impact<br/>D5 schedule, cost, resources<br/>D6 risks · D7 communication"]
    PL --> G2{{"G2 may collect data / instrument?"}}
    G2 --> EX["EX · D8 execute, quality, rights"]
    EX --> MC["MC · D9 monitor, change, advance"]
    MC --> G3{{"G3 advance from DSQ?"}}
    G3 --> CL["CL · D10 transition and close"]
    MC -. relevant change .-> PL
```

Each decision has a sheet: objective, when, owner, inputs, actions, outputs, criterion and reason for the adaptation. **17 adaptation choices** cover the five PMBOK 8 operations.

## 4. SIPA in R3

**S** landfill diversion and income indicators in the acceptance criterion · **I** technological readiness per DSQ (camera < record) · **P** processes P1–P8, inventory, DPIA · **A** gates with risk and benefit criterion. Privacy has its own processes; S, I and A enter as lenses until the P3C.

## 5. Worked example (hypothetical scenario)

The fictitious cooperative CH-1 assesses moving from record (DSQ1) to **instrumented shadow mode with camera (DSQ2)**. The guide asks for: G1 with a manual sampling alternative → image inventory → scope without ranking → **DPIA and controls (G2)** → budget with privacy cost → risks with triggers → transparency dashboard → the agent's recommendation becomes an order only with approval → G3 → fate of the images. **There is no real deployment.**

## 6. What comes next

The example indicates the candidate project for the initial milestones of the next deliverable: deploy a DSQ in a pilot cooperative (need, *business case*, benefits, project charter, management plan).

**Limits:** documentary guide; not applied in the field; without the P3C; legal bases and the need for a DPIA depend on legal analysis; not an official PMI extension.

**References:** [1] PMI. *PMBOK Guide*, 8th ed., 2025. [2] Reciclagem 1 / Privacy 2 Group. P2A, 2026. [3] Reciclagem 1 / Privacy 2 Group. P2B, 2026. [4] Privacy 2 Group. P3A, 2026.

<!-- AVISO-IA:INICIO -->
*AI use: Generative AI (Claude Sonnet 5.5) supported structuring, tables and translation; the group is responsible for the content (CNPq, 2026). Additionally, OpenAI Codex (GPT-6 model) supported visual review of the diagrams, LaTeX adjustments and verification of this deliverable's PDFs.*
<!-- AVISO-IA:FIM -->
