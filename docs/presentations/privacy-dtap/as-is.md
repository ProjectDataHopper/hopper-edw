<!-- Privacy and a working DTAP street — As-Is (deck 1 of 2). Speaker notes are in HTML comments below each slide. -->

---

<!-- Slide 1 / 16 -->
# Privacy and a working DTAP street
## As-Is situation & problem statement

*Hopper EDW · Enterprise Data Warehouse*
Deck 1 of 2 — the problems only, no solutions yet.
Prepared for Matt Casters & EDW stakeholders.

<!-- Speaker notes: Purpose of this deck: agree on the problem before anyone proposes a fix. Deck 2 will brainstorm methodology and software. Ask the room to hold back on solutions until the last slide. -->

---

<!-- Slide 2 / 16 -->
## Context: the EDW in a DTAP street

**The organisation**
- Governmental organisation
- Software delivery through a **DTAP street**: Development → Test → Acceptance → Production
- Many source applications, built by separate development teams, feed the EDW

**The EDW chain (in every environment)**
- Source apps publish via **Kafka topics** (CRUD messages) or **DB extracts**
- Landed in a **data lake**, modelled in a **Data Vault (DV)**, derived into a **Business Vault (BV)** and **Data Marts (DM)**
- Consumed by **reports and dashboards**

```
Source applications → Kafka topics / DB extracts → Data lake → DV → BV → DM → Reports / dashboards
(× 4 environments: D, T, A, P)
```

<!-- Speaker notes: The whole chain exists four times. Every layer depends on the content of the layer before it — which is why the content of the source environments matters so much for everything downstream. -->

---

<!-- Slide 3 / 16 -->
## The rule

> “No production data shall be present on non-production environments — unless it is properly masked to hide PII.”
> — Organisational decision

- **Why it makes sense:** in line with general GDPR principles such as *data minimisation* and *purpose limitation*: personal data should not be spread to places that don't need it.
- **What it means for the EDW:** D, T and A may only contain **masked** production data or **non-production** (synthetic / test) data.
- **What this deck accepts:** the rule is a given. The question is **how to keep delivering a reliable EDW** while respecting it.

<!-- Speaker notes: Make clear we're not debating the rule. We only name GDPR principles in general terms; no legal claims are made here. Privacy officers in the room: this deck is on your side of the rule. -->

---

<!-- Slide 4 / 16 -->
## How it used to work

```
            Apps → Kafka/extracts → Lake → DV → BV → DM → Reports
  D  ◄──┐   [realistic base from refresh] + synthetic data (team)
  T  ◄──┤   [realistic base from refresh] + synthetic data (team)
  A  ◄──┤   [realistic base from refresh] + synthetic data (team)
  P  ───┘   refresh = copy of production
```

- Copies of production (“refreshes”) were made available to develop against.
- Source-application teams generated synthetic data **on top** of that.
- Already an issue for the EDW: cross-application referential integrity under heavy pressure.

<!-- Speaker notes: Even in the "good old days" it wasn't great: the synthetic overlay from each team didn't line up across applications. But at least most of the data was realistic. -->

---

<!-- Slide 5 / 16 -->
## What changed: refreshes have stopped

```
            Apps → Kafka/extracts → Lake → DV → BV → DM → Reports
  D  ◄─╳─   synthetic data only (per team)  → DV/BV/DM built on it
  T  ◄─╳─   synthetic data only (per team)  → DV/BV/DM built on it
  A  ◄─╳─   synthetic data only (per team)  → DV/BV/DM built on it
  P         real data — no longer copied anywhere
```

- No more refreshes from production.
- Non-prod content = synthetic data, generated independently by each source-app team.
- Every downstream EDW layer in D/T/A (DV, BV, DM, reports) is built on that content.

<!-- Speaker notes: This is the pivot of the deck. The amber boxes are not "broken" — the pipelines still run — but what they contain no longer resembles production. -->

---

<!-- Slide 6 / 16 -->
## Who is hurt, and how

| Stakeholder | Impact |
|---|---|
| Data engineers | Can't write meaningful data tests; can't tell a load bug from bad test data. |
| Report & dashboard builders | Build on junk and non-representative content; results can't be judged. |
| Ops, scheduling, DBA, network | Can't predict how loads and queries behave in production. |
| Source application teams | Each generates its own synthetic data; must onboard new data *before* it exists in P. |
| Architects | Cross-application integrity and test strategy have no owner across the street. |
| Security & privacy officers | Must be confident the rule holds — also for every new workaround. |
| Business users | Indirectly: issues that could have been found in D/T/A surface in production. |
| **Common thread** | **Everybody tests against data that doesn't resemble reality.** |

<!-- Speaker notes: Check with the room whether anyone is missing. The "architects" and "business users" lines are interpretations, not reported complaints — invite them to correct. -->

---

<!-- Slide 7 / 16 -->
## Problem 1: Production behaviour can't be predicted

**Symptom**
- Hard to estimate how queries and ETL loads will behave in production
- Affects scheduling, database, ETL tooling and network

**Root cause**
- No representative volumes in D/T/A
- No representative distributions (skew, cardinalities, history depth)

**Consequence**
- Load windows, indexes, partitioning and tuning are effectively first tested in P
- Performance surprises surface late, under production pressure

**Who feels it most:** ops, scheduling, DBA & network; data engineers

<!-- Speaker notes: We have no numbers to share here, and that's partly the point: without representative data in non-prod, nobody can produce them. Skew/cardinality are examples of what 'distribution' means, not measured findings. -->

---

<!-- Slide 8 / 16 -->
## Problem 2: Reports and dashboards can't be built properly

**Symptom**
- Lots of junk data in non-prod
- Non-representative content: values, combinations and trends that don't look like the real thing

**Root cause**
- Synthetic data is generated per application, without the business reality in mind
- No realistic base underneath since refreshes stopped

**Consequence**
- Builders can't judge whether a report is right — only whether it runs
- Validation shifts to production, with real users looking

**Who feels it most:** report & dashboard builders; business users (indirectly)

<!-- Speaker notes: A dashboard on junk data can be technically correct and still impossible to review. The review moves to production. -->

---

<!-- Slide 9 / 16 -->
## Problem 3: Data tests lose their meaning

**Symptom**
- Hard to add data tests: referential integrity, not-null keys/values, uniqueness
- Trial-and-error; many tests fail

**Root cause**
- Test data does not respect the rules the tests check
- A failure can't be attributed: code or data?

**Consequence**
- Nobody cares anymore: “the data is bad” is always available as excuse, even when it isn't the real cause
- Alarm fatigue / broken-windows effect on data quality

**The vicious cycle**
Tests written without realistic data → many tests fail → “the data is bad” explains every failure → failures ignored → real defects hide among the noise ↺

**Who feels it most:** data engineers; architects (test strategy)

<!-- Speaker notes: This is the most corrosive one: it doesn't just slow us down, it erodes the culture of data quality. Once a red test is normal, a red test means nothing. -->

---

<!-- Slide 10 / 16 -->
## Problem 4: Cross-application referential integrity

**Symptom**
- Relations **across** source applications don't hold in non-prod
- Already the case *with* refreshes; worse now

**Root cause**
- Each team generates synthetic data independently, for its own application
- The EDW is precisely where the applications meet

**Consequence**
- DV/BV/DM integration can't really be tested before production
- Feeds Problem 3: RI tests fail “by design”

*Illustrative example:* App A generates its own synthetic customers; App B generates orders referring to customers that exist only in its own test data; App C reuses the same business keys with a different meaning. The EDW integrates on shared business keys → orphan links, unmatched hubs, joins that drop or multiply rows.

<!-- Speaker notes: The example is illustrative, not a specific incident. The point: a single application's test data can be internally consistent and still be useless for the EDW, whose value is integrating across applications. -->

---

<!-- Slide 11 / 16 -->
## Problem 5: Onboarding sources that don't exist in production yet

New or modified source data must be onboarded from D/T/A **before** it exists in production.

**Example**
- A new application is being developed
- A new **Kafka topic** sends CRUD messages
- It must be ingested into the development EDW and data lake, and the integration tested in **DV, BV, DM** — before it reaches P

| Env | New app | Kafka topic | Data lake | DV / BV / DM |
|---|---|---|---|---|
| D | ✓ | ✓ | must ingest | must test |
| T | ✓ | ✓ | must ingest | must test |
| A | ✓ | ✓ | must ingest | must test |
| P | not yet | not yet | — | — |

> **So “read everything from production and mask it” cannot be the whole answer:** for these sources there *is* no production data to mask.

<!-- Speaker notes: This is the constraint that killed the naive idea of 'just read prod and mask it'. Any solution has to work in two modes at once: masked production data for what exists, and non-production data for what doesn't exist in P yet — and both must meet in the same DV/BV/DM. -->

---

<!-- Slide 12 / 16 -->
## Previous attempts, and why these problems are hard

**Tried at organisation level — did not succeed**
- Better synthetic data generators across the source applications
- Data masking on the older Oracle DWH, written in PL/SQL

Both failed for the simple reason that these are very hard problems to solve.

**Why it's inherently hard**
- **Consistency across systems** — masked or generated values must line up across many applications
- **Keys reused across applications** — masking a key in one place breaks joins elsewhere, unless done identically
- **Re-identification risk** — combinations of non-PII fields can still point to a person
- **Statistical fidelity vs. privacy** — the more realistic, the closer to the original
- **Maintenance** — every schema change, in every application, must be followed

<!-- Speaker notes: We don't have a post-mortem of these attempts; the right-hand column lists general reasons why this class of problem is hard, not the documented reasons these specific attempts failed. Worth asking people who were involved. -->

---

<!-- Slide 13 / 16 -->
## Work in progress: conditional data masking (hopper-edw #250)

Source: https://github.com/ProjectDataHopper/hopper-edw/issues/250

**The idea**
- Mask fields in Hopper EDW **source models (.hsm)**, **conditionally per environment** — e.g. mask unless `${LCE}` matches PRD/ACC
- Uses Apache Hop **MaskingPattern** metadata and the **MaskFields** transform, injected in-stream before DV loads, `jdbc:hop-hsm:` queries and previews
- Explicitly **not a security boundary**: devs with direct source-DB credentials can still see raw data

**Documented limits (Hop 2.20.0)**
- DATE/TIMESTAMP: only SET_NULL
- DatabaseMaskingStore commits per distinct new value
- MaskFields only on the Hop engine (not Beam/Spark)
- Masked PII keys need persistent DATABASE-backed patterns with a hashSecret to stay unique across runs

**Why it doesn't solve the whole picture on its own**
- It masks **what flows from the sources**; production data still has to flow into non-prod
- Does not address **D/T/A-only new sources** (Problem 5)
- Does not address **volumes / distributions** as such (Problem 1)
- Does not fix **cross-app consistency of synthetic data** (Problem 4)

<!-- Speaker notes: Present #250 as current thinking, not a decision. It's a useful building block — the gaps column is not a criticism, just what's left of the problem space. Security officers: note the 'not a security boundary' statement. -->

---

<!-- Slide 14 / 16 -->
## The problem space at a glance

| Problem ↓ / stakeholder → | Data eng. | Report builders | Ops / DBA | Source app teams | Architects | Security / privacy | Business users |
|---|---|---|---|---|---|---|---|
| 1 · Prod behaviour unpredictable | ● | ○ | ● |  | ○ |  |  |
| 2 · Reports on junk data | ○ | ● |  |  |  |  | ● |
| 3 · Data tests lose meaning | ● | ○ |  |  | ○ |  | ○ |
| 4 · Cross-app integrity | ● | ● |  | ● | ● |  |  |
| 5 · D/T/A-only sources | ● | ○ |  | ● | ○ | ○ |  |
| Rule must keep holding | ○ | ○ | ○ | ○ | ○ | ● |  |

● primarily hurt · ○ also affected — qualitative reading of the problems above, to be validated with the stakeholders.

In **all** non-production environments (D, T, A) — and every problem is discovered, too late, in P.

<!-- Speaker notes: This matrix is a judgement call based on the problem descriptions, not a survey. Ask each stakeholder group to correct their own column. -->

---

<!-- Slide 15 / 16 -->
## What any solution must answer

**Requirements**
1. Respect the rule: **no unmasked production data** in D/T/A
2. Work for sources that **exist only in D/T/A** (new Kafka topics, changed schemas)
3. Keep **referential integrity across applications**, so DV/BV/DM integration can be tested
4. Give **representative volumes and distributions** for performance and scheduling
5. Make data tests **meaningful again**: a failing test must point to a real cause
6. Be **maintainable** as source schemas change

**Open questions**
- Who owns non-prod data **across** application teams?
- Where is masking a **security boundary**, and where only a convenience?
- How realistic is realistic enough — per stakeholder?
- How do masked-prod data and D/T/A-only data **meet** in the same DV?
- Which re-identification risk is acceptable, and who decides?
- What can the EDW solve alone, and what needs the source teams?

<!-- Speaker notes: These are the yardsticks for deck 2. Any proposal should be scored against all six requirements, not just the one it's best at. -->

---

<!-- Slide 16 / 16 -->
## Next: brainstorm solutions

*Deck 2 of 2*

- **Methodology** — processes, ownership and agreements across the DTAP street and the source-application teams.
- **Software** — tooling in and around Apache Hop / Hopper EDW, building on, and beyond, #250.

Before we start: is anything missing or wrong in this As-Is picture?

<!-- Speaker notes: Close by collecting corrections to the As-Is. Only then move to deck 2. -->
