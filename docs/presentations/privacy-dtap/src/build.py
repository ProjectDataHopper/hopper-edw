#!/usr/bin/env python3
#
# Copyright 2026 i-Bridge bv
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
"""Build as-is.html and as-is.md from one slide list.

Writes both files into this script's parent directory
(docs/presentations/privacy-dtap/).
"""
import html, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent

# ---------- DTAP diagram (inline SVG) ----------
def dtap_svg(mode):
    cols = ["Source apps", "Kafka topics /\nDB extracts", "Data lake", "Data Vault\n(DV)", "Business\nVault (BV)", "Data Marts\n(DM)", "Reports /\ndashboards"]
    rows = [("D", "Development"), ("T", "Test"), ("A", "Acceptance"), ("P", "Production")]
    W, x0, bw, gap, bh = 1140, 150, 118, 22, 50
    ys = [58, 140, 222, 326]
    o = [f'<svg viewBox="0 0 {W} 385" class="dtap" role="img" aria-label="DTAP street data flow">',
         '<defs><marker id="ah%s" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#5b6675"/></marker>'
         '<marker id="ahr%s" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="%s"/></marker></defs>' % (mode, mode, "#2f6f4e" if mode=="before" else "#9aa3ad")]
    # column headers
    for i, c in enumerate(cols):
        cx = x0 + i*(bw+gap) + bw/2
        for j, line in enumerate(c.split("\n")):
            o.append(f'<text x="{cx}" y="{14+j*15}" class="colh" text-anchor="middle">{html.escape(line)}</text>')
    # separator between non-prod and prod
    o.append(f'<line x1="10" y1="306" x2="{W-10}" y2="306" class="sep"/>')
    o.append(f'<text x="{W-12}" y="300" class="seplbl" text-anchor="end">non-production ▲ / production ▼</text>')
    for r, (k, name) in enumerate(rows):
        y = ys[r]
        prod = k == "P"
        o.append(f'<rect x="10" y="{y}" width="40" height="{bh}" rx="6" class="env{" prod" if prod else ""}"/>')
        o.append(f'<text x="30" y="{y+32}" class="envk" text-anchor="middle">{k}</text>')
        o.append(f'<text x="58" y="{y+30}" class="envn">{name}</text>') if False else None
        for i in range(len(cols)):
            x = x0 + i*(bw+gap)
            cls = "box"
            if not prod and mode == "now" and i >= 3: cls += " warn"
            if prod: cls += " pbox"
            o.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="5" class="{cls}"/>')
            lbl = cols[i].split("\n")[0].replace(" /", "")
            short = ["Apps", "Kafka / extracts", "Lake", "DV", "BV", "DM", "Reports"][i]
            o.append(f'<text x="{x+bw/2}" y="{y+30}" class="bt" text-anchor="middle">{short}</text>')
            if i < len(cols)-1:
                o.append(f'<line x1="{x+bw+2}" y1="{y+bh/2}" x2="{x+bw+gap-3}" y2="{y+bh/2}" class="flow" marker-end="url(#ah{mode})"/>')
        if not prod:
            tag = "+ synthetic data (per team)"
            o.append(f'<rect x="{x0}" y="{y+bh+3}" width="{bw+60}" height="20" rx="10" class="syn{" strong" if mode=="now" else ""}"/>')
            o.append(f'<text x="{x0+ (bw+60)/2}" y="{y+bh+17}" class="synt" text-anchor="middle">{tag}</text>')
    # refresh lines on the left
    rx = 100
    col = "#2f6f4e" if mode == "before" else "#9aa3ad"
    dash = "" if mode == "before" else ' stroke-dasharray="6 5"'
    o.append(f'<line x1="50" y1="{ys[3]+bh/2}" x2="{rx}" y2="{ys[3]+bh/2}" stroke="{col}" stroke-width="2.5"{dash}/>')
    o.append(f'<line x1="{rx}" y1="{ys[3]+bh/2}" x2="{rx}" y2="{ys[0]+bh/2}" stroke="{col}" stroke-width="2.5"{dash}/>')
    for y in ys[:3]:
        o.append(f'<line x1="{rx}" y1="{y+bh/2}" x2="{x0-4}" y2="{y+bh/2}" stroke="{col}" stroke-width="2.5"{dash} marker-end="url(#ahr{mode})"/>')
    if mode == "before":
        o.append(f'<text x="88" y="{ys[2]+bh+40}" class="refl" transform="rotate(-90 88 {ys[2]+bh+40})" fill="#2f6f4e">refresh: copy of P</text>')
    else:
        for y in ys[:3]:
            cx, cy = (rx + x0)/2, y + bh/2
            o.append(f'<g class="xmark"><line x1="{cx-9}" y1="{cy-9}" x2="{cx+9}" y2="{cy+9}"/><line x1="{cx-9}" y1="{cy+9}" x2="{cx+9}" y2="{cy-9}"/></g>')
        o.append(f'<text x="88" y="{ys[2]+bh+40}" class="refl" transform="rotate(-90 88 {ys[2]+bh+40})" fill="#a3262a">refreshes STOPPED</text>')
    o.append("</svg>")
    return "".join(x for x in o if x)

def legend(mode):
    if mode == "before":
        return ('<div class="legend"><span><i class="lg ok"></i>Refresh: copy of production into D/T/A</span>'
                '<span><i class="lg syn"></i>Synthetic data added on top by each source-app team</span></div>')
    return ('<div class="legend"><span><i class="lg x"></i>No more refreshes from P</span>'
            '<span><i class="lg syn strong"></i>Non-prod content = synthetic data, generated per team</span>'
            '<span><i class="lg warn"></i>Downstream EDW layers in D/T/A built on that content</span></div>')

# ---------- slides ----------
S = []
def slide(title, body, md, notes, cls=""):
    S.append(dict(title=title, body=body, md=md.strip("\n"), notes=notes.strip(), cls=cls))

slide("Privacy and a working DTAP street",
"""<div class="titlewrap">
<div class="kicker">Hopper EDW &middot; Enterprise Data Warehouse</div>
<h1 class="big">Privacy and a working DTAP street</h1>
<p class="sub">As-Is situation &amp; problem statement</p>
<div class="meta"><span>Deck 1 of 2 &mdash; the problems only, no solutions yet</span><span>Prepared for Matt Casters &amp; EDW stakeholders</span></div>
</div>""",
"""# Privacy and a working DTAP street
## As-Is situation & problem statement

*Hopper EDW · Enterprise Data Warehouse*
Deck 1 of 2 — the problems only, no solutions yet.
Prepared for Matt Casters & EDW stakeholders.""",
"""Purpose of this deck: agree on the problem before anyone proposes a fix. Deck 2 will brainstorm methodology and software. Ask the room to hold back on solutions until the last slide.""", cls="title")

slide("Context: the EDW in a DTAP street",
"""<div class="cols2">
<div>
<h3>The organisation</h3>
<ul>
<li>Governmental organisation</li>
<li>Software delivery through a <b>DTAP street</b>: Development &rarr; Test &rarr; Acceptance &rarr; Production</li>
<li>Many source applications, built by separate development teams, feed the EDW</li>
</ul>
<h3>The EDW chain (in every environment)</h3>
<ul>
<li>Source apps publish via <b>Kafka topics</b> (CRUD messages) or <b>DB extracts</b></li>
<li>Landed in a <b>data lake</b>, modelled in a <b>Data Vault (DV)</b>, derived into a <b>Business Vault (BV)</b> and <b>Data Marts (DM)</b></li>
<li>Consumed by <b>reports and dashboards</b></li>
</ul>
</div>
<div class="chain">
<div class="cbox">Source applications</div><div class="carr">&darr;</div>
<div class="cbox">Kafka topics / DB extracts</div><div class="carr">&darr;</div>
<div class="cbox">Data lake</div><div class="carr">&darr;</div>
<div class="cbox accent">Data Vault (DV)</div><div class="carr">&darr;</div>
<div class="cbox accent">Business Vault (BV)</div><div class="carr">&darr;</div>
<div class="cbox accent">Data Marts (DM)</div><div class="carr">&darr;</div>
<div class="cbox">Reports / dashboards</div>
<div class="cap">&times; 4 environments: D, T, A, P</div>
</div></div>""",
"""## Context: the EDW in a DTAP street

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
```""",
"""The whole chain exists four times. Every layer depends on the content of the layer before it — which is why the content of the source environments matters so much for everything downstream.""")

slide("The rule",
"""<div class="rule">
<div class="quote">&ldquo;No production data shall be present on non-production environments &mdash; unless it is properly masked to hide PII.&rdquo;</div>
<div class="qsrc">Organisational decision</div>
</div>
<div class="cols3 small-gap">
<div class="card"><h4>Why it makes sense</h4><p>In line with general GDPR principles such as <b>data minimisation</b> and <b>purpose limitation</b>: personal data should not be spread to places that don't need it.</p></div>
<div class="card"><h4>What it means for the EDW</h4><p>D, T and A may only contain <b>masked</b> production data or <b>non-production</b> (synthetic / test) data.</p></div>
<div class="card"><h4>What this deck accepts</h4><p>The rule is a given. The question is <b>how to keep delivering a reliable EDW</b> while respecting it.</p></div>
</div>""",
"""## The rule

> “No production data shall be present on non-production environments — unless it is properly masked to hide PII.”
> — Organisational decision

- **Why it makes sense:** in line with general GDPR principles such as *data minimisation* and *purpose limitation*: personal data should not be spread to places that don't need it.
- **What it means for the EDW:** D, T and A may only contain **masked** production data or **non-production** (synthetic / test) data.
- **What this deck accepts:** the rule is a given. The question is **how to keep delivering a reliable EDW** while respecting it.""",
"""Make clear we're not debating the rule. We only name GDPR principles in general terms; no legal claims are made here. Privacy officers in the room: this deck is on your side of the rule.""")

slide("How it used to work",
dtap_svg("before") + legend("before") +
"""<p class="foot-note">Production copies (&ldquo;refreshes&rdquo;) gave non-prod a realistic base. Source-app teams generated synthetic data <b>on top</b> &mdash; already straining cross-application referential integrity in the EDW.</p>""",
"""## How it used to work

```
            Apps → Kafka/extracts → Lake → DV → BV → DM → Reports
  D  ◄──┐   [realistic base from refresh] + synthetic data (team)
  T  ◄──┤   [realistic base from refresh] + synthetic data (team)
  A  ◄──┤   [realistic base from refresh] + synthetic data (team)
  P  ───┘   refresh = copy of production
```

- Copies of production (“refreshes”) were made available to develop against.
- Source-application teams generated synthetic data **on top** of that.
- Already an issue for the EDW: cross-application referential integrity under heavy pressure.""",
"""Even in the "good old days" it wasn't great: the synthetic overlay from each team didn't line up across applications. But at least most of the data was realistic.""", cls="diagram")

slide("What changed: refreshes have stopped",
dtap_svg("now") + legend("now") +
"""<p class="foot-note">The realistic base is gone. What remains in D/T/A is whatever each team generates &mdash; and every EDW layer in D/T/A is built on it.</p>""",
"""## What changed: refreshes have stopped

```
            Apps → Kafka/extracts → Lake → DV → BV → DM → Reports
  D  ◄─╳─   synthetic data only (per team)  → DV/BV/DM built on it
  T  ◄─╳─   synthetic data only (per team)  → DV/BV/DM built on it
  A  ◄─╳─   synthetic data only (per team)  → DV/BV/DM built on it
  P         real data — no longer copied anywhere
```

- No more refreshes from production.
- Non-prod content = synthetic data, generated independently by each source-app team.
- Every downstream EDW layer in D/T/A (DV, BV, DM, reports) is built on that content.""",
"""This is the pivot of the deck. The amber boxes are not "broken" — the pipelines still run — but what they contain no longer resembles production.""", cls="diagram")

slide("Who is hurt, and how",
"""<div class="grid4">
<div class="card"><h4>Data engineers</h4><p>Can't write meaningful data tests; can't tell a load bug from bad test data.</p></div>
<div class="card"><h4>Report &amp; dashboard builders</h4><p>Build on junk and non-representative content; results can't be judged.</p></div>
<div class="card"><h4>Ops, scheduling, DBA, network</h4><p>Can't predict how loads and queries behave in production.</p></div>
<div class="card"><h4>Source application teams</h4><p>Each generates its own synthetic data; must onboard new data <i>before</i> it exists in P.</p></div>
<div class="card"><h4>Architects</h4><p>Cross-application integrity and test strategy have no owner across the street.</p></div>
<div class="card"><h4>Security &amp; privacy officers</h4><p>Must be confident the rule holds &mdash; also for every new workaround.</p></div>
<div class="card"><h4>Business users</h4><p>Indirectly: issues that could have been found in D/T/A surface in production.</p></div>
<div class="card hl"><h4>Common thread</h4><p>Everybody tests against data that doesn&rsquo;t resemble reality.</p></div>
</div>""",
"""## Who is hurt, and how

| Stakeholder | Impact |
|---|---|
| Data engineers | Can't write meaningful data tests; can't tell a load bug from bad test data. |
| Report & dashboard builders | Build on junk and non-representative content; results can't be judged. |
| Ops, scheduling, DBA, network | Can't predict how loads and queries behave in production. |
| Source application teams | Each generates its own synthetic data; must onboard new data *before* it exists in P. |
| Architects | Cross-application integrity and test strategy have no owner across the street. |
| Security & privacy officers | Must be confident the rule holds — also for every new workaround. |
| Business users | Indirectly: issues that could have been found in D/T/A surface in production. |
| **Common thread** | **Everybody tests against data that doesn't resemble reality.** |""",
"""Check with the room whether anyone is missing. The "architects" and "business users" lines are interpretations, not reported complaints — invite them to correct.""")

def problem(n, title, sym, root, cons, md_extra="", extra_html="", who=""):
    body = f"""<div class="pnum">Problem {n}</div>
<div class="scc">
<div class="col"><h4><span class="dot s"></span>Symptom</h4><ul>{''.join(f'<li>{x}</li>' for x in sym)}</ul></div>
<div class="col"><h4><span class="dot r"></span>Root cause</h4><ul>{''.join(f'<li>{x}</li>' for x in root)}</ul></div>
<div class="col"><h4><span class="dot c"></span>Consequence</h4><ul>{''.join(f'<li>{x}</li>' for x in cons)}</ul></div>
</div>{extra_html}<div class="who"><b>Who feels it most:</b> {who}</div>"""
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", html.unescape(s))
    md = f"## Problem {n}: {title}\n\n**Symptom**\n" + "\n".join(f"- {strip(x)}" for x in sym) + \
         "\n\n**Root cause**\n" + "\n".join(f"- {strip(x)}" for x in root) + \
         "\n\n**Consequence**\n" + "\n".join(f"- {strip(x)}" for x in cons) + md_extra + f"\n\n**Who feels it most:** {html.unescape(who)}"
    return body, md

b, m = problem(1, "Production behaviour can't be predicted",
  ["Hard to estimate how <b>queries</b> and <b>ETL loads</b> will behave in production",
   "Affects scheduling, database, ETL tooling and network"],
  ["No representative <b>volumes</b> in D/T/A",
   "No representative <b>distributions</b> (skew, cardinalities, history depth)"],
  ["Load windows, indexes, partitioning and tuning are effectively first tested in P",
   "Performance surprises surface late, under production pressure"], who="ops, scheduling, DBA &amp; network; data engineers")
slide("Problem 1: Production behaviour can't be predicted", b, m,
"""We have no numbers to share here, and that's partly the point: without representative data in non-prod, nobody can produce them. Skew/cardinality are examples of what 'distribution' means, not measured findings.""", cls="problem")

b, m = problem(2, "Reports and dashboards can't be built properly",
  ["Lots of <b>junk data</b> in non-prod",
   "<b>Non-representative content</b>: values, combinations and trends that don't look like the real thing"],
  ["Synthetic data is generated per application, without the business reality in mind",
   "No realistic base underneath since refreshes stopped"],
  ["Builders can't judge whether a report is <i>right</i> &mdash; only whether it runs",
   "Validation shifts to production, with real users looking"], who="report &amp; dashboard builders; business users (indirectly)")
slide("Problem 2: Reports and dashboards can't be built properly", b, m,
"""A dashboard on junk data can be technically correct and still impossible to review. The review moves to production.""", cls="problem")

cycle = """<div class="cycle">
<div class="cstep">Tests written without realistic data</div><div class="carrow">&rarr;</div>
<div class="cstep">Many tests fail</div><div class="carrow">&rarr;</div>
<div class="cstep">&ldquo;The data is bad&rdquo; explains every failure</div><div class="carrow">&rarr;</div>
<div class="cstep">Failures ignored &mdash; nobody cares anymore</div><div class="carrow">&rarr;</div>
<div class="cstep warnstep">Real defects hide among the noise</div>
<div class="cback">&#8634; and the next test is written the same way</div>
</div>"""
b, m = problem(3, "Data tests lose their meaning",
  ["Hard to add data tests: <b>referential integrity</b>, <b>not-null</b> keys/values, <b>uniqueness</b>",
   "Trial-and-error; many tests fail"],
  ["Test data does not respect the rules the tests check",
   "A failure can't be attributed: code or data?"],
  ["Nobody cares anymore: <b>&ldquo;the data is bad&rdquo;</b> is always available as excuse, even when it isn't the real cause",
   "Alarm fatigue / broken-windows effect on data quality"],
  md_extra="\n\n**The vicious cycle**\nTests written without realistic data → many tests fail → “the data is bad” explains every failure → failures ignored → real defects hide among the noise ↺",
  extra_html=cycle, who="data engineers; architects (test strategy)")
slide("Problem 3: Data tests lose their meaning", b, m,
"""This is the most corrosive one: it doesn't just slow us down, it erodes the culture of data quality. Once a red test is normal, a red test means nothing.""", cls="problem")

ri = """<div class="ri">
<div class="riapp"><div class="rih">App A &middot; team A</div><div class="rib">Generates its own synthetic <b>customers</b></div></div>
<div class="riapp"><div class="rih">App B &middot; team B</div><div class="rib">Generates <b>orders</b> referring to customers that exist only in its own test data</div></div>
<div class="riapp"><div class="rih">App C &middot; team C</div><div class="rib">Reuses the same business keys with different meaning &mdash; or invents new ones</div></div>
<div class="riarrow">&darr; &darr; &darr;</div>
<div class="riedw"><b>EDW (DV &rarr; BV &rarr; DM)</b>: integrates on shared business keys &rarr; orphan links, unmatched hubs, joins that drop or multiply rows</div>
<div class="ricap">Illustrative example</div>
</div>"""
slide("Problem 4: Cross-application referential integrity",
"""<div class="pnum">Problem 4</div><div class="cols2 wide-l">
<div><h4><span class="dot s"></span>Symptom</h4><ul><li>Relations <b>across</b> source applications don't hold in non-prod</li><li>Already the case <i>with</i> refreshes; worse now</li></ul>
<h4><span class="dot r"></span>Root cause</h4><ul><li>Each team generates synthetic data independently, for its own application</li><li>The EDW is precisely where the applications meet</li></ul>
<h4><span class="dot c"></span>Consequence</h4><ul><li>DV/BV/DM integration can't really be tested before production</li><li>Feeds Problem 3: RI tests fail &ldquo;by design&rdquo;</li></ul></div>
""" + ri + "</div>",
"""## Problem 4: Cross-application referential integrity

**Symptom**
- Relations **across** source applications don't hold in non-prod
- Already the case *with* refreshes; worse now

**Root cause**
- Each team generates synthetic data independently, for its own application
- The EDW is precisely where the applications meet

**Consequence**
- DV/BV/DM integration can't really be tested before production
- Feeds Problem 3: RI tests fail “by design”

*Illustrative example:* App A generates its own synthetic customers; App B generates orders referring to customers that exist only in its own test data; App C reuses the same business keys with a different meaning. The EDW integrates on shared business keys → orphan links, unmatched hubs, joins that drop or multiply rows.""",
"""The example is illustrative, not a specific incident. The point: a single application's test data can be internally consistent and still be useless for the EDW, whose value is integrating across applications.""", cls="problem")

slide("Problem 5: Onboarding sources that don't exist in production yet",
"""<div class="pnum">Problem 5</div>
<div class="cols2 wide-r">
<div>
<p class="lead">New or modified source data must be onboarded from D/T/A <b>before</b> it exists in production.</p>
<h4>Example</h4>
<ul><li>A new application is being developed</li><li>A new <b>Kafka topic</b> sends CRUD messages</li><li>It must be ingested into the development EDW and data lake, and the integration tested in <b>DV, BV, DM</b> &mdash; before it reaches P</li></ul>
<div class="callout"><b>So &ldquo;read everything from production and mask it&rdquo; cannot be the whole answer:</b> for these sources there <i>is</i> no production data to mask.</div>
</div>
<div>
<table class="onb">
<thead><tr><th></th><th>New app</th><th>Kafka topic</th><th>Data lake</th><th>DV / BV / DM</th></tr></thead>
<tbody>
<tr><th>D</th><td class="y">&#10003;</td><td class="y">&#10003;</td><td class="y">must ingest</td><td class="y">must test</td></tr>
<tr><th>T</th><td class="y">&#10003;</td><td class="y">&#10003;</td><td class="y">must ingest</td><td class="y">must test</td></tr>
<tr><th>A</th><td class="y">&#10003;</td><td class="y">&#10003;</td><td class="y">must ingest</td><td class="y">must test</td></tr>
<tr class="p"><th>P</th><td class="n">not yet</td><td class="n">not yet</td><td class="n">&mdash;</td><td class="n">&mdash;</td></tr>
</tbody></table>
<p class="cap2">The only data for this source is non-production data.</p>
</div></div>""",
"""## Problem 5: Onboarding sources that don't exist in production yet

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

> **So “read everything from production and mask it” cannot be the whole answer:** for these sources there *is* no production data to mask.""",
"""This is the constraint that killed the naive idea of 'just read prod and mask it'. Any solution has to work in two modes at once: masked production data for what exists, and non-production data for what doesn't exist in P yet — and both must meet in the same DV/BV/DM.""")

slide("Previous attempts, and why these problems are hard",
"""<div class="cols2">
<div>
<h3>Tried at organisation level &mdash; did not succeed</h3>
<div class="card att"><h4>Better synthetic data generators across the source applications</h4></div>
<div class="card att"><h4>Data masking on the older Oracle DWH, written in PL/SQL</h4></div>
<p class="muted">Both failed for the simple reason that these are very hard problems to solve.</p>
</div>
<div>
<h3>Why it's inherently hard</h3>
<ul class="hard">
<li><b>Consistency across systems</b> &mdash; masked or generated values must line up across many applications</li>
<li><b>Keys reused across applications</b> &mdash; masking a key in one place breaks joins elsewhere, unless done identically</li>
<li><b>Re-identification risk</b> &mdash; combinations of non-PII fields can still point to a person</li>
<li><b>Statistical fidelity vs. privacy</b> &mdash; the more realistic, the closer to the original</li>
<li><b>Maintenance</b> &mdash; every schema change, in every application, must be followed</li>
</ul>
</div></div>""",
"""## Previous attempts, and why these problems are hard

**Tried at organisation level — did not succeed**
- Better synthetic data generators across the source applications
- Data masking on the older Oracle DWH, written in PL/SQL

Both failed for the simple reason that these are very hard problems to solve.

**Why it's inherently hard**
- **Consistency across systems** — masked or generated values must line up across many applications
- **Keys reused across applications** — masking a key in one place breaks joins elsewhere, unless done identically
- **Re-identification risk** — combinations of non-PII fields can still point to a person
- **Statistical fidelity vs. privacy** — the more realistic, the closer to the original
- **Maintenance** — every schema change, in every application, must be followed""",
"""We don't have a post-mortem of these attempts; the right-hand column lists general reasons why this class of problem is hard, not the documented reasons these specific attempts failed. Worth asking people who were involved.""")

slide("Work in progress: conditional data masking (hopper-edw #250)",
"""<div class="cols2">
<div>
<h3>The idea</h3>
<ul>
<li>Mask fields in Hopper EDW <b>source models (.hsm)</b>, <b>conditionally per environment</b> &mdash; e.g. mask unless <code>${LCE}</code> matches PRD/ACC</li>
<li>Uses Apache Hop <b>MaskingPattern</b> metadata and the <b>MaskFields</b> transform, injected in-stream before DV loads, <code>jdbc:hop-hsm:</code> queries and previews</li>
<li>Explicitly <b>not a security boundary</b>: devs with direct source-DB credentials can still see raw data</li>
</ul>
<h3>Documented limits (Hop 2.20.0)</h3>
<ul class="tight">
<li>DATE/TIMESTAMP: only SET_NULL</li>
<li>DatabaseMaskingStore commits per distinct new value</li>
<li>MaskFields only on the Hop engine (not Beam/Spark)</li>
<li>Masked PII keys need persistent DATABASE-backed patterns with a hashSecret to stay unique across runs</li>
</ul>
</div>
<div>
<h3>Why it doesn't solve the whole picture on its own</h3>
<ul class="gaps">
<li>It masks <b>what flows from the sources</b>; production data still has to flow into non-prod</li>
<li>Does not address <b>D/T/A-only new sources</b> (Problem 5)</li>
<li>Does not address <b>volumes / distributions</b> as such (Problem 1)</li>
<li>Does not fix <b>cross-app consistency of synthetic data</b> (Problem 4)</li>
</ul>
<p class="src">github.com/ProjectDataHopper/hopper-edw/issues/250</p>
</div></div>""",
"""## Work in progress: conditional data masking (hopper-edw #250)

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
- Does not fix **cross-app consistency of synthetic data** (Problem 4)""",
"""Present #250 as current thinking, not a decision. It's a useful building block — the gaps column is not a criticism, just what's left of the problem space. Security officers: note the 'not a security boundary' statement.""")

M = [("1 &middot; Prod behaviour unpredictable", ["p","s","p","","s","",""]),
     ("2 &middot; Reports on junk data", ["s","p","","","","","p"]),
     ("3 &middot; Data tests lose meaning", ["p","s","","","s","","s"]),
     ("4 &middot; Cross-app integrity", ["p","p","","p","p","",""]),
     ("5 &middot; D/T/A-only sources", ["p","s","","p","s","s",""]),
     ("Rule must keep holding", ["s","s","s","s","s","p",""])]
hdr = ["Data eng.", "Report builders", "Ops / DBA", "Source app teams", "Architects", "Security / privacy", "Business users"]
sym = {"p": '<span class="m p" title="primary">&#9679;</span>', "s": '<span class="m s" title="affected">&#9675;</span>', "": ""}
rows = "".join(f"<tr><th>{r}</th>" + "".join(f"<td>{sym[c]}</td>" for c in cs) + "</tr>" for r, cs in M)
mdsym = {"p": "●", "s": "○", "": ""}
slide("The problem space at a glance",
f"""<table class="matrix"><thead><tr><th>Problem &darr; / stakeholder &rarr;</th>{''.join(f'<th>{h}</th>' for h in hdr)}</tr></thead><tbody>{rows}</tbody></table>
<div class="legend mt"><span>{sym['p']} primarily hurt</span><span>{sym['s']} also affected</span><span class="muted">Qualitative reading of the problems above &mdash; to be validated with the stakeholders.</span></div>
<p class="foot-note">In <b>all</b> non-production environments (D, T, A) &mdash; and every problem is discovered, too late, in P.</p>""",
"## The problem space at a glance\n\n| Problem ↓ / stakeholder → | " + " | ".join(hdr) + " |\n|" + "---|"*(len(hdr)+1) + "\n" +
"\n".join("| " + html.unescape(r) + " | " + " | ".join(mdsym[c] for c in cs) + " |" for r, cs in M) +
"\n\n● primarily hurt · ○ also affected — qualitative reading of the problems above, to be validated with the stakeholders.\n\nIn **all** non-production environments (D, T, A) — and every problem is discovered, too late, in P.",
"""This matrix is a judgement call based on the problem descriptions, not a survey. Ask each stakeholder group to correct their own column.""")

slide("What any solution must answer",
"""<div class="cols2">
<div>
<h3>Requirements</h3>
<ol class="req">
<li>Respect the rule: <b>no unmasked production data</b> in D/T/A</li>
<li>Work for sources that <b>exist only in D/T/A</b> (new Kafka topics, changed schemas)</li>
<li>Keep <b>referential integrity across applications</b>, so DV/BV/DM integration can be tested</li>
<li>Give <b>representative volumes and distributions</b> for performance and scheduling</li>
<li>Make data tests <b>meaningful again</b>: a failing test must point to a real cause</li>
<li>Be <b>maintainable</b> as source schemas change</li>
</ol>
</div>
<div>
<h3>Open questions</h3>
<ul class="q">
<li>Who owns non-prod data <b>across</b> application teams?</li>
<li>Where is masking a <b>security boundary</b>, and where only a convenience?</li>
<li>How realistic is realistic enough &mdash; per stakeholder?</li>
<li>How do masked-prod data and D/T/A-only data <b>meet</b> in the same DV?</li>
<li>Which re-identification risk is acceptable, and who decides?</li>
<li>What can the EDW solve alone, and what needs the source teams?</li>
</ul>
</div></div>""",
"""## What any solution must answer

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
- What can the EDW solve alone, and what needs the source teams?""",
"""These are the yardsticks for deck 2. Any proposal should be scored against all six requirements, not just the one it's best at.""")

slide("Next: brainstorm solutions",
"""<div class="titlewrap next">
<div class="kicker">Deck 2 of 2</div>
<h1 class="big">Next: brainstorm solutions</h1>
<div class="cols2 nextcols">
<div class="card"><h4>Methodology</h4><p>Processes, ownership and agreements across the DTAP street and the source-application teams.</p></div>
<div class="card"><h4>Software</h4><p>Tooling in and around Apache Hop / Hopper EDW &mdash; building on, and beyond, #250.</p></div>
</div>
<p class="sub2">Before we start: is anything missing or wrong in this As-Is picture?</p>
</div>""",
"""## Next: brainstorm solutions

*Deck 2 of 2*

- **Methodology** — processes, ownership and agreements across the DTAP street and the source-application teams.
- **Software** — tooling in and around Apache Hop / Hopper EDW, building on, and beyond, #250.

Before we start: is anything missing or wrong in this As-Is picture?""",
"""Close by collecting corrections to the As-Is. Only then move to deck 2.""", cls="title")

# ---------- HTML ----------
CSS = r"""
*{box-sizing:border-box}html,body{margin:0;height:100%;background:#1d232b;overflow:hidden}
body{font-family:"Segoe UI","Helvetica Neue",Arial,"Liberation Sans",sans-serif;color:#1f2933}
#stage{position:absolute;left:50%;top:50%;width:1280px;height:720px;transform-origin:0 0}
.slide{position:absolute;inset:0;background:#fff;padding:54px 64px 64px;display:none;flex-direction:column}
.slide.active{display:flex}
.slide::before{content:"";position:absolute;left:0;top:0;bottom:0;width:10px;background:#ffe615}
.slide h2{font-size:34px;font-weight:600;margin:0 0 22px;color:#16202b;letter-spacing:-.2px}
.slide h3{font-size:21px;margin:0 0 10px;color:#2b4a6f;font-weight:600}
.slide h4{font-size:19px;margin:0 0 6px;color:#16202b;font-weight:600}
.slide p,.slide li{font-size:21px;line-height:1.4}
.slide ul,.slide ol{margin:0 0 16px;padding-left:22px}.slide li{margin:0 0 5px}
.content{flex:1;min-height:0;display:flex;flex-direction:column}
.footer{position:absolute;left:64px;right:64px;bottom:20px;display:flex;justify-content:space-between;font-size:13px;color:#7b8794;border-top:1px solid #e4e7eb;padding-top:8px}
code{font-family:Consolas,"DejaVu Sans Mono",monospace;font-size:.88em;background:#f1f3f5;padding:1px 5px;border-radius:3px}
b{font-weight:600}
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:44px;flex:1}
.cols2.wide-l{grid-template-columns:1.15fr .85fr}.cols2.wide-r{grid-template-columns:1fr 1fr}
.cols3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.cols3 .card p{font-size:21px}.cols3 .card h4{font-size:21px;margin-bottom:10px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:1fr;gap:18px;flex:1;max-height:520px}
.card{background:#f5f7f9;border:1px solid #e1e5ea;border-radius:8px;padding:20px 22px}
.card p{font-size:19px;margin:0;line-height:1.35}
.card.hl{background:#16202b;border-color:#16202b}.card.hl h4,.card.hl p{color:#fff}.card.hl h4{color:#ffe615}
.muted{color:#6b7785}
/* title */
.slide.title{background:#16202b;color:#fff}
.titlewrap{margin:auto 0;max-width:1060px}
.kicker{font-size:18px;letter-spacing:2px;text-transform:uppercase;color:#ffe615;margin-bottom:18px}
h1.big{font-size:64px;margin:0 0 14px;font-weight:600;line-height:1.1;color:#fff}
.sub{font-size:30px;color:#c9d2dc;margin:0 0 46px}
.meta{display:flex;gap:40px;font-size:17px;color:#9aa8b6;border-top:1px solid #3a4655;padding-top:16px}
.slide.title .footer{color:#6f7d8c;border-color:#2d3846}
.next .card{background:#222d3a;border-color:#334255}.next .card h4{color:#ffe615}.next .card p{color:#d7dee6}
.nextcols{margin-top:20px;flex:none}.sub2{font-size:22px!important;color:#c9d2dc;margin-top:36px}
/* chain */
.chain{display:flex;flex-direction:column;align-items:center;justify-content:center}
.cbox{width:300px;text-align:center;padding:7px 10px;border:1.5px solid #9fb0c3;border-radius:6px;font-size:17px;background:#fff}
.cbox.accent{background:#eaf0f7;border-color:#2b4a6f;color:#16202b;font-weight:600}
.carr{color:#7b8794;font-size:15px;line-height:17px}.cap{margin-top:10px;font-size:16px;color:#2b4a6f;font-weight:600}
/* rule */
.rule{background:#16202b;color:#fff;border-radius:10px;padding:30px 40px;margin-bottom:28px}
.quote{font-size:34px;line-height:1.3;font-weight:500}.qsrc{margin-top:12px;color:#ffe615;font-size:16px;letter-spacing:1px;text-transform:uppercase}
/* diagram */
svg.dtap{width:100%;height:auto;max-height:432px}
.dtap .colh{font-size:13px;fill:#4a5562;font-weight:600}
.dtap .box{fill:#eaf0f7;stroke:#2b4a6f;stroke-width:1.3}.dtap .box.pbox{fill:#16202b;stroke:#16202b}
.dtap .box.warn{fill:#fdf1d6;stroke:#c8891a}
.dtap .bt{font-size:14px;fill:#16202b}.dtap .pbox+text{fill:#fff}
.dtap .env{fill:#2b4a6f}.dtap .env.prod{fill:#16202b}.dtap .envk{font-size:22px;font-weight:700;fill:#fff}
.dtap .flow{stroke:#5b6675;stroke-width:1.5}
.dtap .sep{stroke:#9aa3ad;stroke-dasharray:4 4}.dtap .seplbl{font-size:12px;fill:#7b8794}
.dtap .syn{fill:#fff;stroke:#8b6fb3;stroke-width:1.2}.dtap .syn.strong{fill:#efe8f8}
.dtap .synt{font-size:12px;fill:#5b3f8a}
.dtap .refl{font-size:13px;font-weight:700;text-anchor:middle}
.dtap .xmark line{stroke:#a3262a;stroke-width:3.5;stroke-linecap:round}
.legend{display:flex;gap:28px;font-size:15px;color:#3e4c59;margin-top:6px;flex-wrap:wrap}
.legend.mt{margin-top:14px}
.lg{display:inline-block;width:22px;height:12px;border-radius:3px;margin-right:7px;vertical-align:-1px}
.lg.ok{background:#2f6f4e}.lg.syn{background:#fff;border:1.5px solid #8b6fb3}.lg.syn.strong{background:#efe8f8}
.lg.warn{background:#fdf1d6;border:1.5px solid #c8891a}.lg.x{background:#a3262a}
.foot-note{font-size:17px!important;color:#3e4c59;margin:10px 0 0;border-left:4px solid #ffe615;padding-left:12px}
.slide.diagram h2{margin-bottom:12px}
/* problems */
.pnum{position:absolute;top:24px;right:64px;font-size:14px;letter-spacing:2px;text-transform:uppercase;color:#a3262a;font-weight:700}
.scc{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.scc .col{background:#f5f7f9;border-radius:8px;padding:22px 24px;border-top:4px solid #9aa3ad}
.scc .col:nth-child(1){border-top-color:#c8891a}.scc .col:nth-child(2){border-top-color:#2b4a6f}.scc .col:nth-child(3){border-top-color:#a3262a}
.scc li{font-size:23px;margin-bottom:12px}.scc h4{font-size:21px;margin-bottom:12px}
.dot{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:8px}
.dot.s{background:#c8891a}.dot.r{background:#2b4a6f}.dot.c{background:#a3262a}
.cycle{display:grid;grid-template-columns:1fr 26px 1fr 26px 1fr 26px 1fr 26px 1fr;align-items:center;margin-top:20px;gap:0}
.cstep{background:#16202b;color:#fff;border-radius:6px;padding:9px 10px;font-size:16px;text-align:center;min-height:62px;display:flex;align-items:center;justify-content:center}
.cstep.warnstep{background:#a3262a}.carrow{text-align:center;color:#5b6675;font-size:20px}
.cback{grid-column:1/-1;text-align:center;font-size:15px;color:#a3262a;margin-top:6px;font-weight:600}
.slide.problem .scc + .cycle{margin-top:18px}
.who{margin-top:auto;margin-bottom:8px;font-size:19px;color:#2b4a6f;background:#eaf0f7;border-radius:6px;padding:10px 16px}.who b{color:#16202b}
/* RI */
.ri{display:flex;flex-direction:column;gap:9px}
.riapp{border:1.5px solid #8b6fb3;border-radius:7px;overflow:hidden}
.rih{background:#efe8f8;color:#5b3f8a;font-weight:600;font-size:15px;padding:4px 12px}.rib{font-size:16px;padding:6px 12px}
.riarrow{text-align:center;color:#a3262a;font-size:20px;letter-spacing:30px}
.riedw{background:#fdf1d6;border:1.5px solid #c8891a;border-radius:7px;padding:10px 12px;font-size:16px}
.ricap{font-size:13px;color:#7b8794;text-align:right}
/* onboarding */
.lead{font-size:21px!important}
.callout{background:#16202b;color:#fff;border-radius:8px;padding:14px 18px;font-size:18px;line-height:1.4}
.callout b{color:#ffe615}
table{border-collapse:collapse}
.onb{width:100%;font-size:16px;margin-top:6px}.onb th,.onb td{border:1px solid #d5dbe1;padding:10px 8px;text-align:center}
.onb thead th{background:#2b4a6f;color:#fff;font-weight:600}.onb tbody th{background:#eaf0f7;font-size:20px}
.onb td.y{background:#efe8f8;color:#5b3f8a}.onb tr.p th{background:#16202b;color:#fff}.onb td.n{background:#f1f3f5;color:#7b8794;font-style:italic}
.cap2{font-size:16px!important;color:#5b3f8a;margin-top:10px}
/* attempts */
.card.att{margin-bottom:12px;border-left:5px solid #a3262a}.card.att h4{margin:0;font-weight:500}
ul.hard li{margin-bottom:9px}
ul.tight li{font-size:19px;margin-bottom:3px}
ul.gaps li{margin-bottom:10px}
.src{font-size:14px!important;color:#7b8794;margin-top:20px}
/* matrix */
.matrix{width:100%;font-size:17px}
.matrix th,.matrix td{border-bottom:1px solid #e1e5ea;padding:11px 8px;text-align:center}
.matrix thead th{font-size:15px;color:#2b4a6f;vertical-align:bottom;border-bottom:2px solid #2b4a6f}
.matrix tbody th{text-align:left;font-weight:600;white-space:nowrap}
.matrix thead th:first-child{text-align:left;color:#7b8794;font-weight:500}
.m{font-size:22px;line-height:1}.m.p{color:#a3262a}.m.s{color:#2b4a6f}
.legend .m{font-size:17px}
ol.req li{margin-bottom:9px}ul.q li{margin-bottom:9px}
/* notes */
#notes{position:fixed;left:0;right:0;bottom:0;max-height:34vh;overflow:auto;background:#fffbe0;border-top:3px solid #ffe615;padding:14px 24px;font-size:16px;line-height:1.45;color:#1f2933;display:none;z-index:10}
#notes.show{display:block}#notes .nh{font-weight:700;font-size:12px;letter-spacing:1.5px;text-transform:uppercase;color:#7b6a00;margin-bottom:4px}
.speaker-notes{display:none}
#help{position:fixed;right:12px;top:10px;color:#7b8794;font-size:12px;z-index:5;transition:opacity 1s}#help.gone{opacity:0}
@media print{html,body{overflow:visible;background:#fff}#stage{position:static;transform:none!important}.slide{display:flex!important;position:relative;page-break-after:always;height:720px}#notes,#help{display:none!important}@page{size:1280px 720px;margin:0}}
"""
JS = r"""
(function(){
var slides=[].slice.call(document.querySelectorAll('.slide')),cur=0,stage=document.getElementById('stage'),notes=document.getElementById('notes');
function fit(){var s=Math.min(window.innerWidth/1280,window.innerHeight/720);stage.style.transform='scale('+s+') translate(-50%,-50%)';stage.style.transformOrigin='0 0';stage.style.left='50%';stage.style.top='50%';stage.style.transform='translate(-50%,-50%) scale('+s+')';stage.style.transformOrigin='center center';}
function show(i){cur=Math.max(0,Math.min(slides.length-1,i));slides.forEach(function(s,k){s.classList.toggle('active',k===cur)});
 var n=slides[cur].querySelector('.speaker-notes');notes.innerHTML='<div class="nh">Speaker notes &middot; slide '+(cur+1)+'</div>'+(n?n.innerHTML:'');
 if(location.hash!=='#'+(cur+1))history.replaceState(null,'','#'+(cur+1));}
document.addEventListener('keydown',function(e){var k=e.key;
 if(k==='ArrowRight'||k==='PageDown'||k===' '||k==='ArrowDown'){show(cur+1);e.preventDefault();}
 else if(k==='ArrowLeft'||k==='PageUp'||k==='ArrowUp'){show(cur-1);e.preventDefault();}
 else if(k==='Home')show(0);else if(k==='End')show(slides.length-1);
 else if(k==='n'||k==='N')notes.classList.toggle('show');
 else if(k==='f'||k==='F'){if(!document.fullscreenElement)document.documentElement.requestFullscreen&&document.documentElement.requestFullscreen();else document.exitFullscreen();}});
document.addEventListener('click',function(e){if(e.target.closest('#notes')||e.target.closest('a'))return;if(e.clientX<window.innerWidth/3)show(cur-1);else show(cur+1);});
window.addEventListener('resize',fit);window.addEventListener('hashchange',function(){var h=parseInt(location.hash.slice(1),10);if(h&&h-1!==cur)show(h-1);});
setTimeout(function(){document.getElementById('help').classList.add('gone')},3000);if(location.hash)document.getElementById('help').classList.add('gone');fit();var h=parseInt(location.hash.slice(1),10);show(h?h-1:0);
if(/[?&]notes/.test(location.search))notes.classList.add('show');
})();
"""
N = len(S)
parts = []
for i, s in enumerate(S, 1):
    h2 = "" if s["cls"] == "title" else f"<h2>{html.escape(s['title'])}</h2>"
    parts.append(f'<section class="slide {s["cls"]}" data-title="{html.escape(s["title"])}">{h2}<div class="content">{s["body"]}</div>'
                 f'<div class="footer"><span>Hopper EDW &middot; Privacy in the DTAP street &middot; As-Is</span><span>{i} / {N}</span></div>'
                 f'<aside class="speaker-notes">{html.escape(s["notes"])}</aside></section>')
doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Privacy and a working DTAP street &mdash; As-Is</title><style>{CSS}</style></head><body>
<div id="help">&larr; &rarr; / click to navigate &middot; n: notes &middot; f: fullscreen</div>
<div id="stage">{''.join(parts)}</div><div id="notes"></div><script>{JS}</script></body></html>"""
(OUT / "as-is.html").write_text(doc)

md = ["<!-- Privacy and a working DTAP street — As-Is (deck 1 of 2). Speaker notes are in HTML comments below each slide. -->\n"]
for i, s in enumerate(S, 1):
    md.append(f"<!-- Slide {i} / {N} -->\n" + s["md"] + f"\n\n<!-- Speaker notes: {s['notes']} -->\n")
(OUT / "as-is.md").write_text("\n---\n\n".join(md))
for i, s in enumerate(S, 1): print(i, s["title"])
