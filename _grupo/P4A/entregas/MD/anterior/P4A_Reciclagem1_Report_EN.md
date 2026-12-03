# Tailored project management guide for Recycling 1 (R3) digital twins (waste picker cooperatives): GPH.SIPA extension applied to PMBOK 8

**SIPA Group:** Privacy 2 · **Component:** Recycling 1 (R3) via waste picker cooperatives (RSRSR3-CC / DSRSR3-CC) · **Code:** 3p2 / 3R31  
**Members:** Filipe Alves de Sousa, Emanuel Brandão de Galvão Correia, Ruben Isaac Dias da Silva and Carlos Eduardo da Silva Papa  
**Professors:** Dr. João Mello da Silva and Dr. Edison Ishikawa  
**Nature:** reusable project management guide, tailored to the R3 component, prepared as an academic extension of PMBOK 8. It is not a PMI publication.

## Abstract

This report proposes a project management guide for Recycling 1 (R3) digital twins, a component of the solid waste system in which waste picker cooperatives carry out selective collection, sorting, transformation and commercialisation. The guide starts from PMBOK 8 (seven domains, 40 processes, six principles, five focus areas and tailoring) and extends it with the SIPA lens — sustainability, innovation, privacy and business analysis with risk-adjusted decisions. The consolidated GPH.SIPA version (P3C) was not available when this work was written; the guide therefore uses as its working basis the official PMBOK 8, the Privacy domain proposal (eight processes, P1–P8) developed by the group and the course material's guidance for the remaining SIPA domains, and marks each element with its status. The central contribution is a matrix that links **R3 characteristic → tailoring choice → PMBOK 8/SIPA practice → responsible party → evidence**, and ten management decisions along the project, each with objective, condition of use, responsible party, inputs, actions, outputs, decision criterion and rationale for the adaptation. A hypothetical scenario — deciding whether to introduce a camera on a cooperative's sorting belt — runs through the guide from the need to the verifications and indicates what will feed the next deliverable (initial project milestones). The work is documentary: it does not report deployment, measurement or field validation.

**Keywords:** digital twin; cooperative-based recycling; waste pickers; PMBOK 8; tailoring; GPH.SIPA; privacy; LGPD.

## 1. Object, sources and method

**Central question.** How can digital twin projects for Recycling 1 be managed with PMBOK 8 practices and the SIPA extension, taking into account the characteristics of the real system they represent?

**Object.** A guide that is **reusable by projects of the R3 component**: it states which practices to adopt, adjust, blend or add, under which conditions and with which evidence. A specific project and its initial milestones are the subject of a later deliverable; here, the project appears only as a demonstration scenario (§8).

**Sources.** (i) PMBOK 8, *Standard* and *Guide* [1] — the official source; used by section, table and figure, without extensive reproduction. (ii) Component descriptions produced by the group: the P2A report (real and digital twin of R3) and the P2B consolidation, which brings together the Digital Mobiliser (DM), Recycling (R3) and Landfill (D) [2, 3], supported by the systemic approach of function, structure, process and context [12] and by the capability tables of the *Digital Twin Consortium* [13]. (iii) The Privacy domain proposal from P3A [4] and the PMBOK 8 synthesis from P3D [5]. (iv) Course material on the SIPA domains (2030 Agenda, Oslo Manual, Frascati and technology readiness levels, LGPD/GDPR/NIST, *Guide to Business Analysis* and ISO 31000) [6]. (v) Standards and literature cited in the references.

**Essential limitation: P3C.** The general GPH.SIPA consolidation (P3C) is the source that this guide should apply. It was **not available to the group** at the time of writing. Rather than presuming its content, we adopt a **GPH.SIPA-P4A working basis**, composed only of what the group can substantiate, and we label each element (Table 1). When P3C is obtained, Table 3 should be reviewed line by line; gaps and conflicts are recorded in §3.3.

**Table 1 — Status labels for each element of the guide.**

| Label | Meaning | May be presented as |
| --- | --- | --- |
| **[PMI]** | PMBOK 8 practice, process or concept, verifiable by section | Official |
| **[P3A]** | Process or concept of the Privacy domain proposed by the group (P1–P8) | Academic proposal, to be validated in P3C |
| **[LENS]** | Guidance from the course's SIPA material for Sustainability, Innovation or Business Analysis, used as a decision criterion, without processes of its own | Course guidance |
| **[R3]** | Fact or assumption about the component, taken from P2A/P2B | Group description |
| **[ADAPT]** | Tailoring choice made by this guide | Group decision, justified and traceable |

**Method.** For each element of PMBOK 8 and of the SIPA basis, we ask: (1) what does the R3 characteristic require in terms of management? (2) which existing practice answers it? (3) is the answer kept, modified, blended, added or dispensed with (the five operations of the *Guide*, ch. 3 [1])? (4) who decides, and what evidence proves that the decision was made? The answer feeds the matrix in §4 and the cards in §5. Original terms in English appear in italics; translations are working translations, not authorised by PMI.

**Limits of the method.** There was no data collection in a cooperative and no interviews; the R3 characteristics come from the group's documents. PMBOK 8 states that the inputs and outputs of chapters 4 and 5 of the *Guide* are examples, not requirements [1]; the same applies to the inputs and outputs of the cards in this guide.

## 2. Delimitation of the R3 component, real and digital

### 2.1 What R3 is

R3 belongs to the solid waste system (SRS), which is part of the P3RD programme (prevention, reduction, digital mobiliser, reuse, recycling and disposal) within the AEDR basic sanitation portfolio (water, sewage, drainage and solid waste) [3]. It is an **open system with a purpose** [R3]: the recycling of dry waste by waste picker cooperatives, with the active participation of the waste pickers themselves as users and decision-makers, not as objects of monitoring.

**Context scale** [R3, per P2B]: selective collection in the Federal District collected more than 53 thousand tonnes of dry waste in 2023; in 2024, the district government maintained 42 contracts with 31 organisations and 1,004 waste pickers; the annual contracted amounts rose from R$ 14 million to R$ 53 million between 2019 and 2023. These figures give an order of magnitude and do not describe a specific cooperative.

### 2.2 Function, structure, process and context (FSPC)

**Table 2 — R3 component overview: real twin and digital twin.** *Source: P2A and P2B [2, 3], condensed.*

| Dimension | Real twin (RSRSR3-CC) | Digital twin (DSRSR3-CC) |
| --- | --- | --- |
| **Function** | Recycle dry waste via cooperatives in four functional groups: C1 selective collection, T1 sorting, T2 transformation (organisational and material) and C2 commercialisation. Results: landfill diversion, work and income, return of materials to the chain, environmental education. | Monitor, predict, simulate, recommend and demonstrate the performance of C1 to C2; generate and update the DSQ(k) reference configurations. |
| **Structure** | Cooperatives, sheds, sorting belts, presses, scales, vehicles, protective equipment, statute and assemblies, apportionment rules, contracts with the SLU, buyers, industry, generators, university. | Weighing, flow, composition, environment and market data (connected scale, sensor, *encoder*, belt camera, mobile phones); materials ontology, business rules, simulation models; four AI agents (A1–A4); APIs and data agreements with the SLU, Sinir, buyers and other twins. |
| **Process** | Sequence C1 → T1 → T2 → C2, with flows of material, information and money. Loss of information at the handovers: what arrives is known only in aggregate; sorting output appears only in the weighing of bales; the sale is recorded without a link to the incoming composition. | Cycle of sense → understand → decide → act → learn, synchronised with the real system at the frequency each decision requires; evolution through a chain of configurations DSQ1, DSQ2, DSQ3, DSQn (configurations table below). |
| **Context** | Waste recovery via cooperatives (C0); SRS (C1); P3RD programme (C2); AEDR portfolio (C3). PNRS, Decree 10.936/2022, Decree 11.413/2023 (certificates within reverse logistics) and Decree 11.414/2023 (Pro-Waste Pickers Programme) [9]. | Same context, with the LGPD governing personal data processing, limited connectivity and energy in the shed, and data governance by the cooperative. |

**Implementable configurations** [R3, P2B]. The twin evolves through a chain of configurations, each compatible with the state of the real system at that moment:

| Configuration | Integration level | Criterion for advancing | Management |
| --- | --- | --- | --- |
| DSQ1 — recording and visibility | Model → shadow | Complete records, checked per period to be defined | Deployment project; operations |
| DSQ2 — instrumented shadow | Shadow | Simulation calibrated with acceptable error (target to be defined) | Project |
| DSQ3 — networked twin | Twin | Agreement among cooperatives and with the SLU | P3RD programme |
| DSQn — reference of the desired future | Twin | Continuous review of targets with the cooperatives | AEDR portfolio |

**AI agents** [R3, P2B]: A1 cooperative assistant (answers, does not decide); A2 weighing, inventory and accountability (audit trail; discrepancies validated by a person); A3 planning and optimisation (recommends, does not order; approval by the coordination or the assembly); A4 cooperative network, MAGS (federated learning, without exchange of raw data).

### 2.3 Actors and boundaries

| Actor | Role in relation to R3 | Position for the project |
| --- | --- | --- |
| Cooperative members and waste pickers | Carry out C1–T2; users and decision-makers of the twin; **data subjects** | Primary stakeholder and data subject |
| Cooperative coordination and assembly | Internal governance; decides on changes; owner of the data | Local decision authority |
| SLU (public authority) | Contracts, oversees and receives accountability reports | Governance and data stakeholder |
| Buyers and industry | Buy recyclables; receive commercialisation records | External stakeholder |
| Generators and residents | Separate at source; address and route handled by the DM twin | Data subjects **outside** R3 |
| Digital Mobiliser (DM) | Origin; receives back the quality of separation by route | Data interface (R3 → DM) |
| Landfill (D) | Receives rejects and physical media | Material interface and data destination interface |
| University and project team | Develops and deploys the twin | Team and supplier |
| ANPD and data protection officer (encarregado) | Authority and privacy function | Compliance stakeholder |

**Boundary of the guide.** In scope: projects that conceive, deploy, evolve or close a digital twin (any DSQ) for R3. Out of scope: the daily operation of the shed (shift scheduling, allocation on the sorting belt), which R3 treats as *operations*, and the projects of the other components (DM, R2, DS), with which only **interfaces** are defined.

### 2.4 Material flows, data flows and interfaces

**Figure 1 — R3 flows and interfaces with DM and D.** Solid arrows: material from generators and rejects sent to landfill. Dashed arrows: information, including the DM interface. Management scenario, not an audited flow. *Own elaboration based on [2, 3].*

<!-- Diagram: four blocks C1 → T1 → T2 → C2 within R3. Generators send material to C1; DM sends registration and route information and receives sorting quality by route. T1 sends rejects to landfill. R3 sends accountability information to SLU and C2 sends sales records to buyers. Alt text: material from generators follows C1–T1–T2–C2; DM is an information interface. -->

```mermaid
flowchart LR
    G["Generators / residents"] -->|separated material| C1
    DM["DM · Mobiliser<br/>registration, route"] -. registration and route .-> C1
    subgraph R3["R3 · cooperative"]
        C1["C1 collection"] --> T1["T1 sorting"] --> T2["T2 transformation"] --> C2["C2 commercialisation"]
    end
    T1 -->|rejects| D["D · Landfill"]
    R3 -. quality by route .-> DM
    R3 -. accountability reporting .-> SLU["SLU"]
    C2 -. sales records .-> B["Buyers"]
```

**Personal data that cross R3** [R3, hypotheses from the P2B inventory; legal bases to be validated with the data protection officer]: cooperative member registration; output per workstation and shift; belt images; movement, posture or biometrics (voluntary ergonomics studies only); residents' addresses (handled by the DM, minimum sharing). Two crossing points deserve attention: the return of quality by route (the shorter the route, the closer to the household) and the A4 agents, which coordinate the network.

### 2.5 Assumptions used

1. The guide applies to projects whose product is a digital twin (any DSQ) of a cooperative or of a network of R3 cooperatives.
2. The data belong to the cooperative; the final decision on changes to operations is human (coordination or assembly).
3. It is not presumed that a sponsor, budget, measurements or real authorisation exist; when they appear, they will be recorded as new facts.
4. It is not presumed that every sensor processes personal data; the inventory (P1) decides.
5. The productive inclusion of waste pickers is a project filter: full automation of sorting is outside the horizon of the component [R3].

## 3. Reading the GPH.SIPA-P4A basis

### 3.1 What PMBOK 8 provides

PMBOK 8 brings together six principles (1AHV holistic view; 2FOV focus on value; 3QPD built-in quality; 4BAL responsible leadership; 5SPA integrated sustainability; 6BEC empowered culture), five focus areas (initiating, planning, executing, monitoring and controlling, closing) and seven performance domains with 40 processes: Governance (9), Scope (6), Schedule (3), Finance (4), Stakeholders (7), Resources (5) and Risk (6) [1, 5]. Chapter 3 of the *Guide* deals with tailoring: what to tailor (life cycle and approach, processes, engagement), five operations on processes (add, modify, remove, blend, align), a four-step process and diagnostics for re-evaluating choices [1, *Guide* ch. 3].

PMBOK 8 **does not mention the digital twin** [5]. It provides the management structure; the specificity of R3 and of the twin comes from this guide.

### 3.2 What the SIPA basis adds

**Table 3 — Elements of the GPH.SIPA-P4A basis, source and decision on use in R3.**

| Element | Source and label | Decision in R3 | Rationale |
| --- | --- | --- | --- |
| Seven domains and 40 processes | PMBOK 8 [PMI] | **Kept** as the skeleton; applied through *tailoring*, not in full | R3 has small, incremental projects; too much process is costly [1] |
| Six principles | PMBOK 8 [PMI] | **Kept** as decision criteria; 5SPA and 4BAL **reinforced** by the waste picker context | Inclusion and sustainability are the purpose of the component |
| Five focus areas | PMBOK 8 [PMI] | **Kept**; cycle repeated for each DSQ configuration | Each DSQ is an increment with initiating, planning, executing, controlling and closing |
| Privacy domain, Who concentration (P1–P8) | P3A [P3A] | **Added** as project processes, with gates; **blended** with Stakeholders and Risk | Data on cooperative members, images and residents; the DPIA (RIPD) precedes DSQ2 [R3] |
| Additions and changes to the 13 Stakeholder and Risk processes | P3A §7.1 [P3A] | **Modified** as per Table 8 | Data subjects outside the project; harm to the person as a risk criterion |
| Sustainability (Birth concentration: scope and schedule) | SIPA material [LENS]; principle 5SPA [PMI] | **Added as a criterion** in Scope and Schedule (SDGs, landfill diversion, income) | The function of R3 is in itself sustainable; it remains to make it measurable in the project |
| Innovation (Means concentration: finance and resources) | SIPA material [LENS] | **Added as a criterion** in Finance and Resources (technology readiness per configuration, R&D versus deployment) | Each DSQ has a different maturity |
| Business analysis with risk-adjusted decisions (Consolidation concentration: governance) | SIPA material [LENS] | **Added as a criterion** in Governance (decision to start, to advance and to change) | The guide needs to say when it is worth starting and advancing |
| Four concentrations (Consolidation, Birth, Means, Who) | Course; analytical grouping, not from PMI [5] | **Kept** to organise the reading | They facilitate integration across SIPA groups |
| System twin and project twin | P2B; P3A [R3] | **Added** the two-level rule: the system twin feeds the project's risk register | A twin project generates and consumes data about itself |

### 3.3 Gaps and conflicts to validate

1. **P3C absent.** The processes and interfaces actually approved for Sustainability, Innovation and Business Analysis are unknown; we treat them as lenses. **Validate** in P3C.
2. **Privacy may have changed in the consolidation.** The codes P1–P8 are the group's; P3C may have merged or renamed them. **Validate**.
3. **Principles.** The supporting material says that the inclusion of principles in GPH.SIPA will be dealt with in P3C; this guide uses the six PMBOK 8 principles that are already official, without creating new ones.
4. **Number of domains per group.** The course material is ambiguous as to whether each SIPA group develops one domain or all four; we adopt one (Privacy) in depth and the other three as lenses.
5. **Potential naming conflict.** The component code appears as RSRSR3-CC/DSRSR3-CC (P2) and SRSR3.SIPA-CC/DSRSR3.SIPA-CC (group identification); this report uses the first pair for the systems and the group code only in the identification.

## 4. Tailoring criteria for R3

### 4.1 PMBOK 8 variables read for R3

The *Guide* lists variables that influence tailoring: criticality, scale, duration, complexity, industry standards, culture, number of stakeholders and project management maturity [1, *Guide* §3.2]. The table reads them for R3.

| Variable | Typical reading in R3 | Effect on management |
| --- | --- | --- |
| Criticality | To be assessed per project: errors may affect income, data subjects' rights and operational safety; images and personal data may raise the criticality of DSQ2 | Controls proportionate to verified impacts, including privacy, inclusion and safety |
| Scale | Small per cooperative; large across the network | Small projects, lean plan; the network requires integration |
| Duration | Short increments per DSQ; long programme | Repeated cycles; gates per configuration |
| Complexity | Sociotechnical, with many interfaces | Interface map and data agreements |
| Industry standards | PNRS, decrees, LGPD and, where applicable, certification mechanisms | Check accountability and data protection requirements applicable to the project |
| Culture | Self-management, assembly, tacit knowledge | Participatory governance; simple communication |
| Stakeholders | Many and heterogeneous (waste pickers, SLU, buyers, residents) | Differentiated engagement, including passive data subjects |
| Maturity | Low to medium in project management and in data | Ready-made templates, training, university support |

### 4.2 Life cycle and approach

**Choice** [ADAPT]: a **hybrid** approach per configuration. Within each DSQ, predictive planning for what is regulated or has a high cost of error (data inventory, DPIA, legal requirements, milestone schedule), and adaptive, incremental delivery for what depends on field learning (calibration, interface, training). Each DSQ is an **increment** with the five focus areas. PMBOK 8 presents the combination of predictive and adaptive as a hybrid approach and accepts its choice on the basis of product, team and culture criteria [1, *Standard* ch. 4; *Guide* §3.4].

**Management hierarchy** [R3, P2B]: the day's shift roster and the allocation on the sorting belt are **operations**; the deployment of each DSQ is a **project**; the network of cooperatives and the contracts are the P3RD **programme**; the investment priority is the AEDR **portfolio**. The guide regulates the *project* level and declares its interfaces with the other three.

### 4.3 Central matrix: R3 characteristic → tailoring → practice → responsible party → evidence

This is the matrix that shows what "tailored" means. The *Operation* column uses the five from the *Guide*: **A**dd, **M**odify, **R**emove, **B**lend, a**L**ign. Responsible parties are roles, not people; the actual assignment is up to the project.

**Table 4 — R3 guide tailoring matrix.**

| # | R3 characteristic | Tailoring choice | Practice (PMBOK 8 / SIPA) | Op. | Responsible | Evidence |
| ---: | --- | --- | --- | :-: | --- | --- |
| 1 | Self-management: the assembly decides; the data belong to the cooperative [R3] | Local decision authority; lean committee with cooperative representation | *Initiate Project or Phase*; *Assess and Implement Changes* [PMI] | M | Cooperative coordination; project manager | Minutes or term; decision log |
| 2 | Productive inclusion is a project filter [R3] | Exclusion criterion in scope: no surveillance and no replacement of waste pickers | *Elicit and Analyze Requirements*; *Define Scope* [PMI]; 5SPA and 4BAL | A | Project manager; waste picker representatives | Requirements; acceptance criteria; list of exclusions |
| 3 | Personal data of cooperative members, images, residents [R3] | Processes P1–P8 with gates before new personal data processing starts | P1–P8 [P3A]; *Identify Stakeholders*; *Identify Risks* [PMI] | A | Data protection officer; project manager | Inventory; DPIA; decision log |
| 4 | Low digital maturity; limited connectivity and energy [R3] | Simple increments; offline operation; embedded training | *Plan Communications Management*; *Lead the Team* [PMI] | M | Project manager; technical team | Communications plan; offline test; training record |
| 5 | Restricted financial resources; variable income [R3] | Budget per configuration with reserve; explicit privacy cost | *Estimate Costs*; *Develop Budget*; *Monitor and Control Finances* [PMI]; Innovation [LENS] | M | Project manager; cooperative treasury | Budget per DSQ; reserve; variances |
| 6 | Multi-organisational network [R3] | Data and role agreements; harmonised processes | *Plan Sourcing Strategy*; *Manage Communications* [PMI] | L | Project manager; SLU; cooperatives | Agreements; responsibility matrix |
| 7 | Evolution through the DSQ(k) chain [R3] | Milestones = DSQ advancement criteria; validation per configuration | *Develop Schedule*; *Validate Scope* [PMI]; Sustainability [LENS] | M | Project manager; coordination | Milestone schedule; validation minutes |
| 8 | AI agents recommend, do not decide [R3] | Human decision rule; log of approved recommendations | *Manage Project Execution*; *Assess and Implement Changes* [PMI] | A | Coordination or assembly | Audit trail; approval record |
| 9 | Accountability and, where applicable, mass certification [R3] | Weighing reconciliation requirement; quality verification | *Manage Quality Assurance* [PMI]; 3QPD | A | Quality lead; project manager | Reconciliation; quality report |
| 10 | Return flow R3 → DM and destination of media in D [R3] | Agreed limits on sharing and on data destination | *Integrate and Align Project Plans* [PMI]; P2 and P8 [P3A] | L | Project manager; data protection officer | Data agreement; destination record |
| 11 | System twin and project twin [R3] | System data feed the project's risk register | *Monitor Risks*; *Monitor and Control Project Performance* [PMI] | B | Project manager | Risk register with measured triggers |
| 12 | Tacit knowledge and turnover [R3] | Knowledge capture per increment; lessons per DSQ | *Manage Project Knowledge* [PMI] | M | Team; coordination | Lessons log; materials ontology |
| 13 | Socio-environmental purpose: landfill diversion, income [R3] | Sustainability indicators in the acceptance criteria | Sustainability [LENS]; 5SPA [PMI] | A | Project manager; coordination | Indicators with baseline or plan to obtain one |
| 14 | Uneven technological maturity across DSQs [R3] | Readiness level and type of activity (R&D, prototype, deployment) per configuration | Innovation [LENS]; *Estimate Resources* [PMI] | A | Technical team; university | Readiness sheet per DSQ |
| 15 | Decisions under uncertainty and limited resources [R3] | "Worth starting / advancing?" gate with explicit risk criterion | Business analysis [LENS]; *Initiate Project or Phase*; *Plan Risk Management* [PMI] | A | Coordination; project manager | Gate record; criterion and decision |
| 16 | Not every project buys from third parties [R3] | Omit supplier selection when there is no acquisition; otherwise formalize according to applicable rules, including data clauses | *Plan Sourcing Strategy* [PMI] | R | Project manager | Reason for non-application or procurement instrument |
| 17 | Small project [R3] | Scope and schedule plans combined, with traceability | *Plan Scope Management*; *Plan Schedule Management* [PMI] | B | Project manager | Lean integrated plan |

The 17 rows cover the five operations: add (2, 3, 8, 9, 13, 14, 15), modify (1, 4, 5, 7, 12), remove (16), blend (11, 17) and align (6, 10). No operation dispenses with a legal or contractual requirement [1, *Guide* §3.3].
## 5. The guide: ten management decisions across the R3 project

Each decision is a **card**: objective, when it applies, owner, inputs, actions, outputs and evidence, decision criterion, and reason for tailoring. The cards follow the order of the project and may be repeated for each DSQ configuration. They are not new PMBOK 8 processes: they group official processes [PMI] and, where indicated, proposed processes [P3A]. Inputs and outputs are examples for tailoring, not requirements.

**Figure 2 — The ten decisions and the five focus areas, with the gates.** The three gates (G1, G2, G3) are decision points of the guide; the dashed arrow indicates the return to planning when a relevant change occurs. *Own elaboration.*

<!-- Diagram: five blocks IN, PL, EX, MC, CL. IN: D1, D2. PL: D3–D7. EX: D8. MC: D9. CL: D10. Gates G1 (worth starting), G2 (new personal data processing or camera) and G3 (advance from DSQ). Dashed arrow from MC to PL: "relevant change". Alt text: ten decisions distributed across five focus areas, with three gates. -->

```mermaid
flowchart LR
    IN["IN · D1 delimit and decide<br/>D2 stakeholders and data subjects"] --> G1{{"G1 worth starting?"}}
    G1 --> PL["PL · D3 scope · D4 privacy and impact<br/>D5 schedule, cost, resources<br/>D6 risks · D7 communication"]
    PL --> G2{{"G2 personal data / camera?"}}
    G2 --> EX["EX · D8 execute, quality, rights"]
    EX --> MC["MC · D9 monitor, change, advance"]
    MC --> G3{{"G3 advance from DSQ?"}}
    G3 --> CL["CL · D10 transition and close"]
    MC -. relevant change .-> PL
```

### D1 — Delimit the project and decide whether it is worth starting (G1)

| Field | Content |
| --- | --- |
| **Objective** | Define which increment of the twin (which DSQ, in which cooperative) will be addressed and decide, with an explicit criterion, whether it is worth starting. |
| **When** | Before any detailed planning; repeat for each new DSQ or project. |
| **Owner** | Cooperative coordination or general assembly (decides); project manager (prepares); university (technical support). |
| **Inputs** | Need and gap observed; FSPC description of the component (Table 2); legal constraints; available resources (or their absence). |
| **Actions** | Choose one DSQ as the boundary; survey alternatives; estimate effort and risks as orders of magnitude; assess technology readiness; state hypotheses wherever there is no sponsor, budget, or authorization. |
| **Outputs / evidence** | Record of gate G1 (decision, criterion, date, decision-makers); list of hypotheses; project delimitation. |
| **Decision criterion** | Is the need verifiable? Is there a simpler alternative? Is the risk to people (data, income) acceptable with the planned controls? Is there an owner to sustain the benefits? If any answer is "I don't know", start only a learning increment. |
| **Reason for tailoring** | Cooperatives have little financial slack and decide in general assembly; the gate informs a lean project charter and brings in risk-adjusted business analysis [LENS]. **Operation:** Modify *Initiate Project or Phase* (row 1) and Add the gate (row 15). |

### D2 — Identify stakeholders and data subjects

| Field | Content |
| --- | --- |
| **Objective** | Know who is affected and which personal data will be processed, including those who do not take part in the project. |
| **When** | At initiation; review when the purpose, the technology, or the sharing changes. |
| **Owner** | Project manager; data protection officer (encarregado); waste picker representatives. |
| **Inputs** | Actors and boundaries (§2.3); flows in Figure 1; preliminary data inventory (P2B). |
| **Actions** | Perform *Identify Stakeholders* with the category "personal data subject"; perform P1 (inventory by data item, purpose, direction, and frequency of the flow: model, shadow, or twin) [P3A]; mark who is outside the project (DM residents). |
| **Outputs / evidence** | Stakeholder register with data subjects; initial inventory of data and flows; interface map. |
| **Decision criterion** | Does each data item have an identified purpose, data subject, and destination? What is not necessary to the function does not enter. |
| **Reason for tailoring** | R3 processes cooperative member data, images and, through route feedback, information linked to households; the distinction between stakeholder and data subject is essential [P3A]. **Operation:** Add P1 and Modify *Identify Stakeholders* (row 3). |

### D3 — Define scope and requirements with an inclusion filter

| Field | Content |
| --- | --- |
| **Objective** | Fix what the increment delivers and what it will not do, with productive inclusion as the filter. |
| **When** | Planning, before budgeting. |
| **Owner** | Project manager; waste pickers and coordination; technical team. |
| **Inputs** | Delimitation (D1); stakeholders (D2); sustainability criteria. |
| **Actions** | *Elicit and Analyze Requirements* with cooperative members in the shed; *Define Scope* with an explicit list of exclusions (no individual ranking, no individual monitoring of workers, no full automation); weighing reconciliation requirement; socio-environmental indicators (landfill diversion, income) with a baseline or a plan to obtain one. |
| **Outputs / evidence** | Prioritized requirements; scope statement with exclusions; acceptance criteria; traceability requirements. |
| **Decision criterion** | Is the requirement necessary for the function? Does it preserve the waste picker as decision-maker? Is it verifiable? |
| **Reason for tailoring** | R3 eliminates individual surveillance (the reference paper envisaged gloves and a camera per worker; the group redesigned this into per-workstation metrics) [2, 3]. **Operation:** Add exclusions (row 2), indicators (row 13), and a quality requirement (row 9). |

### D4 — Plan privacy and assess impact (G2)

| Field | Content |
| --- | --- |
| **Objective** | Decide purpose, proposed legal basis, roles, retention and controls **before** starting new personal data processing or instrumenting. |
| **When** | Before starting the processing planned for the DSQ, installing a camera, or integrating personal data with another twin; the decision is recorded at G2. |
| **Owner** | Data protection officer (encarregado) and coordination (decide); project manager (integrates); legal advisory (support). |
| **Inputs** | Inventory (D2); twin architecture; flow map. |
| **Actions** | P2 plan privacy management; P3 assess impacts (decide whether a DPIA (RIPD) is warranted, following ANPD guidance [10], and record the decision); P4 select proportional controls: aggregation by workstation, local processing, disposal after metric extraction, access restriction, retention. |
| **Outputs / evidence** | Privacy plan; impact assessment record and, when warranted, DPIA; controls plan with owners; record of gate G2. |
| **Decision criterion** | Without an inventory, a purpose, a validated legal basis and a decision on the DPIA (RIPD), no personal data processing or instrumentation starts. This guide requires a DPIA (RIPD) before DSQ2 with a camera as a project condition [3]; whether the law requires a DPIA depends on the specific case [10]. |
| **Reason for tailoring** | Conveyor belt images and per-workstation production data can re-identify people or become an instrument of pressure. **Operation:** Add P2–P4 as a gate (row 3). |

### D5 — Plan schedule, costs, and resources per configuration

| Field | Content |
| --- | --- |
| **Objective** | Build a milestone schedule, budget, and resources per DSQ, so that each advance has a criterion and a planned cost. |
| **When** | Planning; review at each change. |
| **Owner** | Project manager; cooperative treasury; university. |
| **Inputs** | Scope (D3); controls (D4); DSQ advance criteria. |
| **Actions** | *Develop Schedule* with milestones = advance criteria (complete records, calibration with accepted error, network agreement); *Estimate Costs* and *Develop Budget* per DSQ, with reserve and a privacy cost line (DPIA, training, handling of data subject requests); *Estimate Resources* with a technology readiness card; blend scope and schedule plans when the project is small. |
| **Outputs / evidence** | Milestone schedule; budget per DSQ with reserve; resource plan; readiness card. |
| **Decision criterion** | Does the budget cover the full data lifecycle (including disposal)? Will the technical resource be available after the transition? |
| **Reason for tailoring** | Cooperative income varies; hidden privacy and maintenance costs make continuity unviable [P3A §7.2]. **Operation:** Modify *Estimate Costs*/*Develop Budget* (row 5), Modify *Develop Schedule* (row 7), Blend plans (row 17), Add readiness (row 14). |

### D6 — Plan risks and responses

| Field | Content |
| --- | --- |
| **Objective** | Treat risks to the project and risks to people in the same register, with triggers measured by the twin. |
| **When** | Planning; review at each G and at each change. |
| **Owner** | Project manager; data protection officer (encarregado); coordination. |
| **Inputs** | Inventory; impact assessment; operating history of the system twin. |
| **Actions** | *Plan Risk Management* with an impact scale that includes harm to the data subject and the waste picker's earnings; *Identify Risks* with privacy categories (cause, event, consequence for the person); *Perform Risk Analysis*; *Plan Risk Responses* (including acceptance of residual risk with a named owner); link the project risk register to the system twin's indicators. |
| **Outputs / evidence** | Risk register with triggers; impact scale; responses and owners. |
| **Decision criterion** | High residual risk to a person requires a recorded decision by the coordination or the general assembly. |
| **Reason for tailoring** | Risk to the project does not exhaust risk to the person [P3A]; the system twin produces data that feeds project risk (P2B). **Operation:** Modify (additions in Table 8) and Blend (row 11). |

### D7 — Plan communications and engagement

| Field | Content |
| --- | --- |
| **Objective** | Ensure that cooperative members, SLU, buyers, and data subjects understand what is recorded, for what purpose, and how to complain. |
| **When** | Planning; reinforce before G2 and before each DSQ. |
| **Owner** | Project manager; coordination; data protection officer (encarregado). |
| **Inputs** | Stakeholders and data subjects; privacy plan; connectivity and digital literacy limitations. |
| **Actions** | *Plan Stakeholder Engagement* and *Plan Communications Management* with simple channels (general assembly, a panel visible in the shed, short messages), accessible language, information on purpose and on the rights channel; communication agreement with SLU and buyers. |
| **Outputs / evidence** | Lean engagement and communications plan; transparency panel for cooperative members; data agreements. |
| **Decision criterion** | Can the cooperative member explain what the twin records about them? If not, revise. |
| **Reason for tailoring** | The culture is one of general assembly; connectivity is limited; passive data subjects exist outside the project. **Operation:** Modify (row 4) and Align (row 6). |

### D8 — Execute, ensure quality, and honor rights

| Field | Content |
| --- | --- |
| **Objective** | Execute the increment with verifiable quality, active privacy controls, and human decision over the agents' recommendations. |
| **When** | Execution of the DSQ under way. |
| **Owner** | Project manager; technical team; coordination; data protection officer (encarregado). |
| **Inputs** | Plans (D3–D7); approved controls; channels for data subjects. |
| **Actions** | *Manage Project Execution* and *Manage Quality Assurance* (reconcile weighing, validate discrepancies per person); *Manage Stakeholder Engagement* and *Manage Communications* (record data subject requests); P5 manage communication and rights; P6 implement controls and handle incidents (distinguish a privacy event from a security incident) [P3A]; record every agent recommendation and the associated human decision; *Lead the Team* (training at the workstation). |
| **Outputs / evidence** | Quality report; audit trail; records of data subject requests; evidence of controls; training record. |
| **Decision criterion** | A weighing discrepancy without human validation is not consolidated; a recommendation without approval does not become an order. |
| **Reason for tailoring** | The agents recommend and the cooperative decides [R3]; quality depends on mass traceability. **Operation:** Add a human decision rule (row 8) and quality (row 9). |

### D9 — Monitor, change, and decide whether to advance from DSQ (G3)

| Field | Content |
| --- | --- |
| **Objective** | Verify whether the increment met its criteria and decide whether to advance, repeat, or stop. |
| **When** | At each milestone and at the end of each DSQ. |
| **Owner** | Coordination or general assembly (decides); project manager; data protection officer (encarregado). |
| **Inputs** | Performance reports; twin indicators; requested changes; privacy records. |
| **Actions** | *Monitor and Control Project Performance*; *Validate Scope* with the acceptance criteria; *Monitor Risks* with privacy triggers; *Assess and Implement Changes* (new purpose, new data item, new supplier return to D4); P7 review the effectiveness of controls, including the effect on people; effectiveness indicators of the data subject channel. |
| **Outputs / evidence** | Record of gate G3; change requests decided; plan updates; performance report. |
| **Decision criterion** | Advance if (i) the DSQ advance criteria are met, (ii) residual risk is accepted with an owner, (iii) no new purpose without assessment. |
| **Reason for tailoring** | The twin evolves in a chain; each step needs proof of readiness. **Operation:** Modify *Validate Scope* and *Assess and Implement Changes* (rows 1, 7, 8). |

### D10 — Transition and close

| Field | Content |
| --- | --- |
| **Objective** | Hand the increment over to the cooperative's operation, decide the fate of the data, and record the learning. |
| **When** | End of each DSQ and of the project. |
| **Owner** | Project manager; coordination; data protection officer (encarregado); team. |
| **Inputs** | Results and validations; updated inventory; retention requirements. |
| **Actions** | *Close Project or Phase*; P8 decide on retention, transfer, or deletion of each data set and of the physical media (agreed with the landfill, D); transfer operation and maintenance to an owner in the cooperative; *Manage Project Knowledge* (lessons, materials ontology); final report in the PMBOK 8 format (§2.1.6.9, see §11). |
| **Outputs / evidence** | Record of data fate and future responsibilities; transition statement; lessons learned; final report. |
| **Decision criterion** | Close only with a named operations owner and a decided data fate. |
| **Reason for tailoring** | Closing the project does not end data processing; the twin continues in operation. **Operation:** Add P8 (row 10) and Modify knowledge capture (row 12). |

## 6. SIPA in the R3 context

Table 5 shows how each SIPA letter influences project decisions. Privacy has its own processes [P3A], supported by the NIST Privacy Framework [11]; the others enter as **lenses** [LENS] until confirmed in P3C. Examples refer to the shed and the twin, **without claiming real implementation**.

**Table 5 — Contribution of S, I, P, and A to the guide's decisions.**

| SIPA domain | Concentration (discipline) | Decisions influenced | Example in the shed/cooperative | Example in the digital twin | Evidence | Condition |
| --- | --- | --- | --- | --- | --- | --- |
| **S** Sustainability | Birth (scope, schedule) | D3, D5, D9 | Landfill diversion and income-per-member indicator enters the acceptance criterion | Panel with mass diverted per material, reconciled with weighing | Indicator with baseline or plan to obtain one | [LENS] + 5SPA [PMI] |
| **I** Innovation | Means (finance, resources) | D1, D5 | Decide whether the step is R&D, prototype, or deployment; do not budget a pilot as production | Readiness card per DSQ; DSQ2 (camera) with lower readiness than DSQ1 (records) | Readiness card; type of activity | [LENS] |
| **P** Privacy | Who (stakeholders, risks) | D2, D4, D6, D7, D8, D10 | Panel that the cooperative member sees; no individual ranking | DPIA before the camera; images processed locally | Inventory; DPIA; record of fate | [P3A] |
| **A** Business analysis with risk-adjusted decisions | Consolidation (governance) | D1, D6, D9 | General assembly decides with an explicit risk and benefit criterion | Gates G1–G3 with record of criterion and decision | Gate register | [LENS] |

**How they influence each other.** Sustainability and privacy may compete: monitoring more increases traceability (credit certificates) but also identification. The guide resolves this through the criterion of **necessity** (D3, D4): collect the minimum needed to prove the mass and protect the waste picker. Innovation and business analysis compete for resources: gate G1 prevents starting a pilot without an owner to sustain it.

## 7. Privacy applied to R3: P1–P8, gates, and inclusions

### 7.1 The eight processes applied

**Table 6 — Processes P1–P8 [P3A] applied to R3.** The input and output columns are examples.

| Process | Decision | In R3 | Card |
| --- | --- | --- | --- |
| P1 Identify data subjects and data | Which data and from whom | Cooperative member register; production per workstation; images; DM addresses; direction of flow (route feedback is a twin flow) | D2 |
| P2 Plan privacy management | Purpose, legal basis to be verified, roles, retention | Roles among cooperative, SLU, university, and other twins; data belong to the cooperative | D4 |
| P3 Assess impacts | Is a DPIA warranted? What risks to people? | DPIA before DSQ2; risk of inferring behavior and of ranking people | D4 |
| P4 Plan responses and controls | Which proportional controls | Aggregation by workstation; local processing; disposal after metrics; restricted access | D4 |
| P5 Manage communication and rights | How to inform and serve data subjects | Panel for cooperative members; channel for requests; referral to the controller | D7, D8 |
| P6 Implement controls and handle incidents | Active controls and response | Evidence of local processing; incident register | D8 |
| P7 Monitor risks and practices | Effectiveness and new purposes | Trigger: agent that starts to cross-reference previously separate data | D9 |
| P8 Close or transfer processing | Fate of data and media | Decision on retention or disposal; agreement with the landfill | D10 |

### 7.2 R3 data inventory and gates

**Table 7 — R3 data, legal basis hypotheses, and gate.** Legal bases are **hypotheses to be validated with the data protection officer (encarregado)** [3]. The LGPD is the Brazilian law on personal data protection [7].

| Data | Purpose | Possible legal basis (LGPD) | Minimum control | Gate |
| --- | --- | --- | --- | --- |
| Cooperative member register | Management, revenue sharing, contracts | Contract performance (art. 7, V); legal obligation (art. 7, II) | Restricted access; minimization | G2 |
| Production per workstation and shift | Planning and revenue sharing | Contract performance; legitimate interest (art. 7, IX), with a balancing test | Aggregation; prohibition of punitive use; transparency to the cooperative member | G2 |
| Conveyor belt images | Flow composition | If people are identifiable, an art. 7 basis must be validated; legitimate interest is only for non-sensitive data after a balancing test [14]. If no person is identifiable, the image contains no personal data | Frame only the conveyor belt; process locally; discard after extracting metrics | **DPIA (RIPD) before DSQ2: guide condition** |
| Identifiable movement or posture | Ergonomics studies | An art. 7 basis to be validated for the purpose and context; do not presume valid consent | Voluntary study; minimization; impact assessment | G2 + general assembly decision |
| Biometrics linked to a person | Ergonomics studies | Sensitive data: validate an art. 11 basis; specific and prominent consent is one possibility if freely given and appropriate in context | Avoid if unnecessary; stronger controls; DPIA (RIPD) | DPIA (RIPD) + general assembly decision |
| Residents' addresses | Collection scheduling | Processed by the DM twin | Minimum sharing between twins | DM–R3 data agreement |

### 7.3 Inclusions and changes to the Stakeholder and Risk processes, in R3

**Table 8 — P3A inclusions applied to R3.** The "Use in R3" column shows this guide's decision; the original inclusions are in [4, §7.1].

| Existing process [PMI] | Type | Use in R3 |
| --- | --- | --- |
| *Identify Stakeholders* | Change and input | Record residents and cooperative members as data subjects; use the P1 inventory |
| *Plan Stakeholder Engagement* | Inclusion | Strategy for passive data subjects (residents): information through the DM |
| *Plan Communications Management* | Inclusion | Requirement to inform the purpose; restriction on sharing with SLU and buyers |
| *Manage Stakeholder Engagement* | Inclusion | Statements from cooperative members and residents handled as issues (P5) |
| *Manage Communications* | Change | Access and retention rules for the panel and the reports |
| *Monitor Stakeholder Engagement* | Inclusion | Indicator of the data subject channel |
| *Monitor Communications* | Inclusion | Verify whether the cooperative member understands the panel |
| *Plan Risk Management* | Inclusion | Impact includes harm to the data subject and to the waste picker's income |
| *Identify Risks* | Inclusion and input | Privacy risk categories (inferring behavior, ranking people, re-identifying by route and time) |
| *Perform Risk Analysis* | Inclusion | Impact scale on data subjects |
| *Plan Risk Responses* | Inclusion | Aggregation, restriction, retention; acceptance by a named owner |
| *Implement Risk Responses* | Inclusion | Evidence of local processing linked to the risk |
| *Monitor Risks* | Inclusion | Triggers for new purpose, technology, or supplier |
## 8. Demonstration: from the real system to practices, artifacts and verifications

**Hypothetical scenario.** The cooperative **CH-1** (fictitious, in the Federal District) has a scale and records only the total weight received per day; sorting productivity appears only after several days of bale weighing. This is the problem described for R3: knowing the aggregate prevents reacting to the variability of the flow [3, 8]. The coordination of CH-1 considers moving from DSQ1 (recording and visibility) to **DSQ2 (instrumented shadow)**, with a camera over the conveyor belt to estimate the composition of the flow. **There is no real sponsor, budget, measurement or authorization**; the scenario serves to walk through the guide, not to claim implementation.

**Table 9 — Walkthrough of the scenario through the guide.**

| Step | Need of the real system | Matrix rows (Table 4) | Practice and sheet | Artifact produced | Verification |
| --- | --- | --- | --- | --- | --- |
| 1. Delimit | Know the composition of the flow on the conveyor belt in order to react within the day | 1, 15 | D1: decide whether it is worth starting DSQ2; alternative: manual sampling per shift | G1 record with alternatives, risk and hypotheses | Does the gate record criteria and decision-makers? Was a simpler alternative compared? |
| 2. Identify | The camera may capture the faces and movements of cooperative members | 3 | D2: P1 inventories images and production data; classifies the flow as shadow (no automatic return to the physical) | Inventory with data subjects, purpose, direction and frequency | Does every flow have a purpose and a data subject? Is nothing collected outside the inventory? |
| 3. Scope | Waste pickers must not become targets of surveillance | 2, 9 | D3: exclusions (no ranking, no individual monitoring); reconcile composition with bale weighing | Scope with exclusions; acceptance criterion: estimated composition checked against weighing | Does any function require identifying a person? If so, review |
| 4. Privacy (G2) | Images are risk data | 3, 10 | D4: P2–P4; decide on a DPIA; controls: frame only the conveyor belt, process locally, discard after metrics | Privacy plan; DPIA; controls plan | Does a DPIA exist before the camera is installed? Do the controls have an owner? |
| 5. Plan | Limited resources; weak power and connectivity | 4, 5, 7, 14 | D5: milestones by advancement criteria (complete records; accepted calibration); budget per DSQ2 with reserve; camera readiness lower than that of recording | Milestone schedule; budget; readiness sheet | Does the budget include the DPIA, training and disposal? |
| 6. Risks | Re-identification by workstation and time; pressure for productivity | 11 | D6: privacy risks in the register, with measured triggers | Risk register; scale with harm to the data subject | Does a high residual risk have a decision by the assembly? |
| 7. Communication | Cooperative members distrust what the camera does | 4, 6 | D7: visible panel, explanation in assembly, channel for questions | Lean plan; transparency panel | Can a cooperative member explain what the camera records? |
| 8. Execute | Agent A3 recommends allocation per workstation | 8, 9 | D8: a recommendation becomes an order only with approval; weighing divergence validated by a person | Audit trail; quality report | Does every recommendation have a recorded human decision? |
| 9. Advance (G3) | Decide whether DSQ2 is useful | 1, 7, 15 | D9: validate against criteria; monitor triggers; assess changes | G3 record; performance report | Were criteria met? Was there a new purpose without assessment? |
| 10. Close | Data and images cannot be left without an owner | 10, 12 | D10: P8 decides the fate of data and media; lessons; transition | Disposition record; DSQ2 lessons | Is there someone responsible for operation? Was the fate of each dataset decided? |

**What the scenario shows.** (i) The need of the real system (knowing the flow) is not abandoned by the privacy filter; it is met in a proportional way (aggregate metrics). (ii) The gates make management decide *before* collecting. (iii) Each artifact points to a row of Table 4, which makes the choices traceable.

**What will feed the next deliverable (initial project milestones).** The DSQ2 scenario exposes risks and dependencies that make **DSQ1 — recording and visibility** the first candidate project to assess in a pilot cooperative. The next deliverable should compare alternatives (manual process, minimal digital recording and camera), set out needs and gaps, measurable benefits, initial risks (Table 9, steps 2, 4 and 6), stakeholders (§2.3) and the guide rules that will support the plan (sheets D1–D10). The choice and authorization of the project, sponsor and figures depend on validation; income and landfill diversion are future benefits, not directly attributable to DSQ1.

## 9. Verification, traceability and use of the guide

### 9.1 Usage checklist

Before applying the guide to an R3 project, check:

1. Are the DSQ and the cooperative delimited (D1)? Is there a record of gate G1?
2. Does the data inventory exist, even if it concludes that there is no personal data (D2)?
3. Does the scope declare exclusions and protect the waste picker as a decision-maker (D3)?
4. Is there a validated legal basis, a decision on the DPIA (RIPD), and controls before starting new personal data processing or instrumenting (D4, G2)?
5. Does each milestone have an advancement criterion and a forecast cost (D5)?
6. Does the risk register include harm to people and triggers of the twin (D6)?
7. Can cooperative members and data subjects find out what is recorded (D7)?
8. Does every agent recommendation have a recorded human decision (D8)?
9. Does a change of purpose, data or supplier return to planning (D9)?
10. Do data and media have a fate and an owner after closure (D10)?

### 9.2 Traceability of the choices

Each sheet cites rows of Table 4; each row of Table 4 cites the PMBOK 8 practice or the proposed domain and the condition label. The table below closes the inverse circuit: from each source to the decision.

| Source | Element | Where it appears in the guide |
| --- | --- | --- |
| PMBOK 8 [1] | Governance processes (initiate, integrate, execute, quality, changes, knowledge, close) | D1, D8, D9, D10 |
| PMBOK 8 [1] | Scope (requirements, define, validate) | D3, D9 |
| PMBOK 8 [1] | Schedule, Finance, Resources | D5 |
| PMBOK 8 [1] | Stakeholders, Risks | D2, D6, D7, D9 |
| PMBOK 8 [1] | Tailoring (Ch. 3 of the *Guide*) | §4; Table 4 |
| P3A [4] | P1–P8; inclusions in the 13 processes | D2, D4, D6–D10; Tables 6 and 8 |
| P2A/P2B [2, 3] | FSPC; DSQ; agents; inventory; legal context | §2; Tables 2 and 7; rows 1–17 |
| SIPA material [6] | S, I, A as lenses | Table 5; rows 13–15 |

### 9.3 How the guide should be revised

Revise (i) when the P3C is obtained (Table 3 and §3.3); (ii) after the first real use in an R3 project (retrospective and PMBOK 8 diagnostics [1, *Guide* §3.6]); (iii) when there is a relevant regulatory change (LGPD, decrees). The PMBOK 8 diagnostics (low-quality deliverables, slow approvals, lack of transparency, poorly engaged stakeholders) serve as a trigger to reopen a row of Table 4.

## 10. Limits, validation and conclusion

**Limits.** (i) The P3C was not available: Sustainability, Innovation and Business Analysis enter as lenses, and Privacy as a proposal by the group. (ii) The guide is documentary: it was not applied in a cooperative, and the legal bases and the need for a DPIA depend on legal analysis in the concrete case. (iii) The characteristics of R3 come from P2A and P2B, which use literature and group protocols and preliminary inventories; they were not verified in the field. (iv) Responsibilities are assigned by role. (v) The Portuguese translation of PMBOK 8 process names is a working translation.

**Recommended validation.** Review by three profiles — project management, data protection and cooperative operation — with the checklist of §9.1; test of the guide in two DSQ projects with different profiles (few personal data; image on the conveyor belt); comparison of Table 3 with the P3C.

**Conclusion.** PMBOK 8 offers the management structure, but it does not say how to manage a digital twin of a waste pickers' cooperative. The contribution of this guide is to make the adaptation explicit: seventeen choices that link R3 characteristics to practices, owners and evidence; ten management decisions with three gates; and the application of the eight privacy processes with the lens of the other SIPA domains. The result is a structure of decisions to be tested, not a promise of compliance nor an official extension.

<!-- AVISO-IA:INICIO (subseção final; apagar tudo entre os marcadores a remove) -->
### 10.1 Use of artificial intelligence

This work used Claude Sonnet 5.5 (Claude Code) and OpenAI Codex (GPT-6) to support the preparation and review of this deliverable. The group verified the result and remains responsible for its content, in line with CNPq Ordinance No. 3,004/2026. AI is neither an author nor a source.

CONSELHO NACIONAL DE DESENVOLVIMENTO CIENTÍFICO E TECNOLÓGICO (CNPq). *Portaria CNPq nº 3.004, of 16 Nov. 2026*: establishes guidelines for the use of Generative Artificial Intelligence (GAI) and Predictive Artificial Intelligence (PAI) models in CNPq-supported scientific research. Diário Oficial da União, Brasília, DF, section 1, extra A, ed. 217-A, p. 1, 18 Nov. 2026. Available at: <https://www.in.gov.br/web/dou/-/portaria-cnpq-n-3.004-de-16-de-novembro-de-2026-745254401>.
<!-- AVISO-IA:FIM -->

## 11. Final report of the work

Following the format of the *Final report*, an output of the *Close Project or Phase* process [1, *Guide* §2.1.6.9], this item summarizes the performance of the **academic work of preparing the guide**, taken as the reported project. It does not claim that a real digital twin project was executed or closed.

| Final report item | Status of the work |
| --- | --- |
| **Summary description** | Preparation of a tailored project management guide for R3 digital twins: delimitation of the component, reading of the GPH.SIPA-P4A base, adaptation criteria, matrix of 17 choices, ten decision sheets with three gates, application of SIPA and demonstration scenario. |
| **Scope objectives and completion evidence** | Scope: reusable guide with practices adopted, adjusted, combined or added, and justified. Completion criterion: sections 2 to 9 produced. Evidence: Tables 2, 3, 4, 5, 6, 7, 8 and 9 and sheets D1–D10. Limit: no field validation and no P3C. |
| **Quality objectives and verification** | Traceability of each choice to the source (§9.2) and condition labels (Table 1). The final check of process names, counts, PT/EN equivalence and consistency among report, poster and lessons **must still be confirmed by the authors**. Page count of the final files to be checked after typesetting. No external review. |
| **Cost objectives and variances** | No financial budget. Team effort not measured in this report. |
| **Validation of the final result** | Documentary synthesis produced; cross-review among the four members and comparison with the P3C pending. Validation by specialists and testing in an R3 project not performed. |
| **Schedule and benefits realization** | Prepared in December 2026; delivery date to be confirmed in the course environment. Benefits of using the guide (faster and more traceable decisions) are **hypotheses to be tested**; no benefit was measured. |
| **Business needs met** | The need for a tailored guide to manage R3 digital twin projects received a structured proposal; its effectiveness depends on validation. |
| **Risks and issues encountered** | (i) P3C unavailable: handled with a working basis and condition labels (§1, §3.3). (ii) Ambiguity about how many SIPA domains belong to each group: one domain with processes and three as lenses. (iii) Risk of presenting a group proposal as official: labels [PMI]/[P3A]/[LENS]. (iv) R3 data come from documents and not from the field: assumptions declared (§2.5). (v) Translation of PMBOK 8 terms: official names preserved in English. (vi) Risk of reference or number errors: final check proposed. |

## References

Numbered in order of first citation. In the text, the number appears in square brackets, with the section where pertinent.

[1] PMI — PROJECT MANAGEMENT INSTITUTE. *The Standard for Project Management and A Guide to the Project Management Body of Knowledge (PMBOK Guide)*. 8th ed. Newtown Square: PMI, 2025. Restricted-access document, obtained by purchase or PMI membership.

[2] GROUP RECYCLING 1 / PRIVACY 2. *Management of the recycling digital twin in cooperatives from the privacy perspective (SIPA)* (*Gestão do gêmeo digital de reciclagem em cooperativas sob a ótica da privacidade (SIPA)*) (P2A). Brasília: PPCA/UnB, 2026. Course deliverable, GPTI.

[3] GROUP RECYCLING 1 / PRIVACY 2. *Consolidation of the digital twins of the solid waste system: Digital Mobilizer, Recycling and Landfill* (*Consolidação dos gêmeos digitais do sistema de resíduos sólidos: Mobilizador Digital, Reciclagem e Aterro*) (P2B). Brasília: PPCA/UnB, 2026. Course deliverable, GPTI.

[4] GROUP PRIVACY 2. *Privacy as a proposed performance domain for PMBOK 8* (*Privacidade como domínio de desempenho proposto para o PMBOK 8*) (P3A). Brasília: PPCA/UnB, 2026. Course deliverable, GPTI.

[5] GROUP PRIVACY 2. *PMBOK 8: principles, focus areas, domains and tailoring* (*PMBOK 8: princípios, áreas de foco, domínios e adaptação sob medida*) (P3D). Brasília: PPCA/UnB, 2026. Course deliverable, GPTI.

[6] SILVA, J. M.; ISHIKAWA, E. *Summary of the SIPA knowledge areas: sustainability, innovation and privacy* (*Resumo das áreas de conhecimento SIPA: sustentabilidade, inovação e privacidade*). Brasília: PPCA/UnB, Oct. 2026. Course material.

[7] BRASIL. *Lei nº 13.709, de 14 de agosto de 2018* (Law No. 13,709 of 14 August 2018). Lei Geral de Proteção de Dados Pessoais (LGPD) (Brazilian General Personal Data Protection Law). Available at: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm.

[8] GIEL, R.; DĄBROWSKA, A. Digital twin concept for manual waste sorting management. *Environment Protection Engineering*, v. 51, n. 1, p. 65-74, 2025. DOI: 10.37190/epe250104.

[9] BRASIL. *Decreto nº 10.936, de 12 de janeiro de 2022* (Decree No. 10,936 of 12 January 2022); *Decreto nº 11.413, de 13 de fevereiro de 2023* (Decree No. 11,413 of 13 February 2023); *Decreto nº 11.414, de 13 de fevereiro de 2023* (Decree No. 11,414 of 13 February 2023). Brasília, DF. Official texts: https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/d10936.htm; https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/decreto/d11413.htm; https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/decreto/d11414.htm.

[10] ANPD — AUTORIDADE NACIONAL DE PROTEÇÃO DE DADOS (Brazilian National Data Protection Authority). *Relatório de Impacto à Proteção de Dados Pessoais (RIPD): perguntas e respostas* (Data Protection Impact Assessment (DPIA): questions and answers). Brasília: ANPD, [n.d.]. Available at: https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/relatorio-de-impacto-a-protecao-de-dados-pessoais-ripd.

[11] NIST — NATIONAL INSTITUTE OF STANDARDS AND TECHNOLOGY. *NIST Privacy Framework: a tool for improving privacy through enterprise risk management*. Version 1.0. Gaithersburg: NIST, 2020. Available at: https://www.nist.gov/privacy-framework.

[12] GHARAJEDAGHI, J. *Systems thinking: managing chaos and complexity*. 3rd ed. Burlington: Morgan Kaufmann, 2011.

[13] DIGITAL TWIN CONSORTIUM (DTC). *Digital twins capabilities periodic table*. Version 1.2. [S.l.]: DTC, 2025.

[14] ANPD — AUTORIDADE NACIONAL DE PROTEÇÃO DE DADOS. *Guia orientativo: hipóteses legais de tratamento de dados pessoais — legítimo interesse* (Guidance on legal bases for personal data processing: legitimate interest). Brasília: ANPD, 2024. Available at: https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_orientativo_hipoteses_legais_tratamento_de_dados_pessoais_legitimo_interesse.
