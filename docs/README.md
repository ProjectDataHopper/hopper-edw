<!--
Copyright 2026 i-Bridge bv

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

     http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->

# Data Hopper EDW documentation index

Documentation for the **Data Hopper EDW** plugin (development **1.2.0-SNAPSHOT**, latest release **1.1.0**). Requires **Apache Hop 2.20.0**. Highlights include **Free SQL / hop-hsm JDBC**, **source modeler** (`.hsm` with JSON and pipeline sources), **metadata harvesting**, optional **load cycle IDs**, **composite hub business keys**, **OpenLineage / Marquez export**, **Hop Lineage View** (`.hlv`), **source-to-target lineage**, catalog version tags, schema validation, multi-DB hardening, and Business Vault incremental loading. See [CHANGELOG.md](../CHANGELOG.md).

**New here?** Read [architecture.adoc](architecture.adoc) (catalog, models, resource definition group), then [getting-started-edw.adoc](getting-started-edw.adoc) to **build** an EDW. To **tour** a finished sample, use [getting-started-retail.adoc](getting-started-retail.adoc) or [getting-started-adventureworks.adoc](getting-started-adventureworks.adoc). Capability list: [feature-overview.adoc](feature-overview.adoc).

Architecture pictures are **committed SVGs** (`docs/images/diagrams/`) generated from PlantUML (`docs/diagrams/`). Do not put Mermaid or Markdown ` ``` ` fences in `.adoc` files.

`mvn package` writes an HTML copy of this guide to `target/generated-docs/` and into the plugin zip at `plugins/misc/hopper-edw/docs/` (open `index.html`).

## Start here

| Document | Description |
|----------|-------------|
| [architecture.adoc](architecture.adoc) | Catalog in/out, resource definition group spine, build vs run, four controls, EDW Journey |
| [presentations/edw-component-explorer.html](presentations/edw-component-explorer.html) | **Clickable EDW overview:** each block opens the layer, the model, screenshots, and the docs behind it |
| [edw-journey.adoc](edw-journey.adoc) | **EDW Journey** perspective: sources → controls → DV/BV/DM → workflows → reports |
| [getting-started-edw.adoc](getting-started-edw.adoc) | **Build an EDW:** source model → catalog → Data Vault → resource definition group → load → BV/DM |
| [getting-started-retail.adoc](getting-started-retail.adoc) | **Tour** the finished retail-example (run the sample workflows) |
| [getting-started-retail-windows.adoc](getting-started-retail-windows.adoc) | **Windows 11:** Hop GUI on Windows, PostgreSQL and Marquez in Ubuntu on WSL2 |
| [getting-started-adventureworks.adoc](getting-started-adventureworks.adoc) | **Tour** AdventureWorks (SQL Server → Postgres DV/BV/DM, bus matrix) |
| [feature-overview.adoc](feature-overview.adoc) | Major plugin capabilities, maturity, and links to deep dives |
| [naming-schemes.adoc](naming-schemes.adoc) | Hop 2.20 naming schemes for EDW models, tables, physical names, record definitions |
| [getting-started-integration-tests.adoc](getting-started-integration-tests.adoc) | Reference walkthrough: Customer 360 and integration test fixtures |
| [hop-web-modelers.md](hop-web-modelers.md) | **Hop Web** modelers (`.hsm`/`.hdv`/`.hbv`/`.hdm`/`.hem`/`.hlv`): SVG canvas, interactions, Hop SPI |
| [search.adoc](search.adoc) | **Search Everywhere**: models (`.hsm`/`.hdv`/`.hbv`/`.hdm`/`.hlv`) and plugin metadata |
| [help/index.adoc](help/index.adoc) | **Dialog help**: HTML opened from Hop GUI Help buttons |
| [training/index.adoc](training/index.adoc) | **Guided training modules** (walkthrough + questionnaire) — start with module 0 |
| [video-series/SERIES.md](video-series/SERIES.md) | **Getting started videos** (issue #224). Short episodes on `retail-example`. Episode 1 is the template |
| [ai-file-schemas/README.md](ai-file-schemas/README.md) | **AI context pack**: XSD/JSON Schema + purpose markdown for models and metadata (Gemini/external AIs) |

## Managers and architects

| Document | Description |
|----------|-------------|
| [enterprise-modeling-and-team-collaboration.adoc](enterprise-modeling-and-team-collaboration.adoc) | **Large programs:** multi-file models, personas, git/catalog, load order, ops and analyst discovery |
| [architecture.adoc](architecture.adoc) | Plugin architecture: catalog, models, resource definition group, validation vs quality |
| [architecture-export.adoc](architecture-export.adoc) | Export SOLUTION architecture, DATA inventory, and aggregated DV/BV/DM ELK Draw.io diagrams |
| [project-documentation.adoc](project-documentation.adoc) | Static HTML+JS documentation set for a Hop project (search, SVG, themes) |
| [presentations/hop-data-vault-overview.md](presentations/hop-data-vault-overview.md) | High-level slide deck: goals, architecture, hybrid warehouses |
| [presentations/edw-component-explorer.html](presentations/edw-component-explorer.html) | Clickable EDW overview: each block opens the layer, the model, screenshots, and the docs behind it |
| [presentations/full-stack-transparency.md](presentations/full-stack-transparency.md) | **20-minute talk:** full-stack transparency (issue #190). Interactive deck: [full-stack-transparency.html](presentations/full-stack-transparency.html), slides: [full-stack-transparency.pptx](presentations/full-stack-transparency.pptx), clickable EDW overview: [edw-component-explorer.html](presentations/edw-component-explorer.html) |
| [presentations/privacy-dtap/README.md](presentations/privacy-dtap/README.md) | **As-Is deck:** privacy-safe non-production data in a DTAP street (issue #250). Open [as-is.html](presentations/privacy-dtap/as-is.html) in a browser. Deck 1 of 2. |

## Data Catalog and sources

| Document | Description |
|----------|-------------|
| [data-catalog.adoc](data-catalog.adoc) | Local catalog setup, namespaces, refresh, **catalog version tags** |
| [resource-definition-group.adoc](resource-definition-group.adoc) | **Resource definition group:** model lists, catalog connection, harvest / gate / load / versions |
| [source-modeler-overview.adoc](source-modeler-overview.adoc) | **Source modeler (`.hsm`)**: PK/FK import, multi-table queries, Free SQL, Source model SQL transform, **Hop Server JDBC / DBeaver** (`jdbc:hop-hsm:`) |
| [generating-data-vault-from-source-model.adoc](generating-data-vault-from-source-model.adoc) | **Generate a raw Data Vault** from source-model tables, queries, JSON, and pipelines (issue #125) |
| [data-type-mappings.adoc](data-type-mappings.adoc) | **Data type mappings**: project pre-model policies, HSM tab, catalog effective layout, load Select Values |
| [target-type-mappings.adoc](target-type-mappings.adoc) | **Target type mappings**: Hop type → native SQL type preferences for generated DDL |
| [source-to-target-lineage.adoc](source-to-target-lineage.adoc) | Field/table lineage, Lineage tab, explainable DDL, catalog publish, drift gate, reverse browser |
| [hop-lineage-view.adoc](hop-lineage-view.adoc) | **Hop Lineage View** (`.hlv`): in-GUI upstream graph over Marquez, export folder, or local models |
| [datavault-source.adoc](datavault-source.adoc) | `DV_SOURCE` record definitions (database, file, **composite**) |
| [datavault-source-database.adoc](datavault-source-database.adoc) | Database-backed source fields |
| [resource-definition-validation.adoc](resource-definition-validation.adoc) | Schema gate action, GUI validate, impact, proposals, HTML/MD reports, DTAP |
| [metadata-harvesting.adoc](metadata-harvesting.adoc) | **Metadata harvest** as a distinct EDW phase: OPS history, `HARVEST_RUN` gate, GUI, apply FKs / generate `.hsm` |
| [data-quality.adoc](data-quality.adoc) | Content quality measure, gate, history, alert sinks (Phase 2) |
| [record-definition-input.adoc](record-definition-input.adoc) | Pipeline transform: **Get Record Definition Names** (catalog definition list/metadata) |
| [record-definition-data-input.adoc](record-definition-data-input.adoc) | Pipeline transform: read **data rows** from a catalog record definition |
| [record-definition-output.adoc](record-definition-output.adoc) | Pipeline transform: write/discover/migrate catalog definitions |
| [record-definition-ddl.adoc](record-definition-ddl.adoc) | Pipeline transform: CREATE/ALTER tables from catalog record definitions |
| [database-table-metadata.adoc](database-table-metadata.adoc) | Pipeline transform: Hop-typed table columns + PK/FK (empty tables OK) |

## Data Vault reference (AsciiDoc)

| Document | Description |
|----------|-------------|
| [datavault-plugin.adoc](datavault-plugin.adoc) | Plugin overview, visual editor, workflows |
| [datavault-configuration.adoc](datavault-configuration.adoc) | Shared Data Vault configuration metadata |
| [dv-hub.adoc](dv-hub.adoc) | Hub metadata |
| [dv-link.adoc](dv-link.adoc) | Link metadata |
| [dv-satellite.adoc](dv-satellite.adoc) | Satellite metadata |
| [dv-integration-modes.adoc](dv-integration-modes.adoc) | Hop managed / external / custom pipelines |
| [datavault-update-action.adoc](datavault-update-action.adoc) | Data Vault Update workflow action |

## Business Vault reference (AsciiDoc)

| Document | Description |
|----------|-------------|
| [dbt-import.adoc](dbt-import.adoc) | Import dbt-core models into Business Vault SQL tables |
| [business-vault-overview.adoc](business-vault-overview.adoc) | `.hbv` modeler and table types |
| [business-vault-scd2.adoc](business-vault-scd2.adoc) | SCD2 generation, multi-satellite mappings |
| [business-vault-pit.adoc](business-vault-pit.adoc) | PIT snapshot schedule, layout, pipelines |
| [business-vault-bridge.adoc](business-vault-bridge.adoc) | BV bridge tables (hub hash keys, optional weight / SQL) |
| [business-vault-sql-view.adoc](business-vault-sql-view.adoc) | SQL business tables: view/table materialization, `ref` / `source` |
| [business-vault-configuration.adoc](business-vault-configuration.adoc) | Embedded `.hbv` configuration |
| [business-vault-update-action.adoc](business-vault-update-action.adoc) | Business Vault Update workflow action |

## Dimensional modeling

| Document | Description |
|----------|-------------|
| [dimensional-modeler-overview.adoc](dimensional-modeler-overview.adoc) | `.hdm` modeler, Kimball table types |
| [dimensional-update-action.adoc](dimensional-update-action.adoc) | Dimensional Update and Publish actions |
| [date-dimension-generator.adoc](date-dimension-generator.adoc) | Generate `dim_date` rows |
| [synthetic-data.adoc](synthetic-data.adoc) | Seeded synthetic rows, including the retail source wave |

## Operations and tooling

| Document | Description |
|----------|-------------|
| [operations.adoc](operations.adoc) | Docker runners, batch orchestration, partial loads, load overview |
| [edw-journey.adoc](edw-journey.adoc) | **EDW Journey** perspective (warehouse map in operate order) |
| [ops-analytics.adoc](ops-analytics.adoc) | Warehouse of the OPS database: source model, vault, Business Vault, star, and load workflows |
| [update-resource-definition-group-action.adoc](update-resource-definition-group-action.adoc) | Preferred multi-model update action (group-scoped) |
| [search.adoc](search.adoc) | Project search for models and plugin metadata (Hop 2.19) |
| [execution-maps.adoc](execution-maps.adoc) | `.hem` execution and lineage graphs |
| [hop-lineage-view.adoc](hop-lineage-view.adoc) | `.hlv` view definitions over OpenLineage backends (OPS overlay, not Marquez run duration) |
| [performance-tuning.md](performance-tuning.md) | Sort memory and pipeline tuning |
| [ai-advisory.md](ai-advisory.md) | AI Help setup and usage |

## Sample Hop projects

| Folder | Document | Role |
|--------|----------|------|
| [../retail-example/](../retail-example/) | [../retail-example/README.md](../retail-example/README.md) | **Learn** — full-stack retail demo |
| [../adventureworks/](../adventureworks/) | [getting-started-adventureworks.adoc](getting-started-adventureworks.adoc) | **Demo / benchmark** — AdventureWorks SQL Server → Postgres (issue #180) |
| [../integration-tests/](../integration-tests/) | [../integration-tests/PROJECT.md](../integration-tests/PROJECT.md) | **Reference / CI** — regression suites |
| [../scripts/](../scripts/) | [../scripts/README.md](../scripts/README.md) | Shared Docker runners |

## Command-line tools

### `hop export`

Hop 2.20's unified diagram export. With this plugin installed it also loads EDW files:

```bash
hop export -f integration-tests/tests/multi-satellite-bv/customer-360.hdv --format svg -o /tmp/customer-360.svg
hop export -f models/retail-f-orders.hdm --format puml -o /tmp/retail-f-orders.puml
hop export -f models/retail-f-orders.hdm --format mermaid -o /tmp/retail-f-orders.mmd
hop export -f models/retail-f-orders.hdm --format drawio -o /tmp/retail-f-orders.drawio
hop export -f models/retail-f-orders.hdm --format pdf -o /tmp/retail-f-orders.pdf
hop export --list-exporters
```

Supported EDW extensions: `.hsm`, `.hdv`, `.hbv`, `.hdm`, `.hem`. Formats: **SVG**, **PDF**, **PlantUML** (`.puml`), **Draw.io** (`.drawio`), **Mermaid** (`.mmd`; execution maps emit a flowchart). Lineage views (`.hlv`) export SVG from an **open** Lineage View tab (the graph is a live session). Multi-model Draw.io rollups stay on `hop architecture-export`. Extra option keys (GUI `DiagramExportOptions.extraOptions`, when the Hop dialog/CLI supplies them): `syntaxStyle` (`CLASS`/`ENTITY`), `diagramType` (`ER`/`CLASS`), `layout` (`ELK`/`SWIMLANE`), `includeDataTypes`, `includeGrain`, `markdownFence`, `includeColumnDetails`.

### `hop svg`

Compatibility CLI for the same SVG painters (pipelines, workflows, `.hsm` / `.hdv` / `.hbv` / `.hdm` / `.hem`). Prefer `hop export` when you are on Hop 2.20.

**Docker (no local Hop install):** from `integration-tests/`:

```bash
cd integration-tests
./run-svg.sh -f tests/multi-satellite-bv/customer-360.hdv \
             -o ../docs/images/customer-360.svg --no-notes
```

**Local Hop** with the plugin installed:

```bash
hop svg -f integration-tests/tests/multi-satellite-bv/customer-360.hdv \
        -o docs/images/customer-360-generated.svg --no-notes
hop svg -s integration-tests/tests/multi-satellite-bv -t /tmp/svg-out -r
hop svg -f integration-tests/tests/basic/load1.hpl -o /tmp/load1.svg
```

Options: `--no-notes`, `--magnification`, `--show-hash-keys` (`.hdv` only), `--project-home`.

### `hop edw-naming-check`

Validate `.hsm` / `.hdv` / `.hbv` / `.hdm` names against project Naming Schemes (Hop's `hop naming-check` covers pipelines, workflows, and metadata). See link:naming-schemes.adoc[EDW naming schemes].

```bash
hop edw-naming-check --project my-project
hop edw-naming-check --path /path/to/project --format json --require-scheme
```

### `hop project-doc`

Generate a self-contained HTML documentation set (search, zoomable SVG, dark/light) for the current project:

```bash
hop project-doc -e retail-example-docker-pg \
  -t ${PROJECT_HOME}/work/documentation
```

See [project-documentation.adoc](project-documentation.adoc).

## Internal design notes

See [plans/](plans/) — not part of the end-user documentation path.

Screenshots: [images/](images/)