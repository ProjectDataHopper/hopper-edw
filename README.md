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

# Data Hopper EDW

![EDW](docs/images/edw-logo.svg)

Apache Hop plugins to design, generate, and operate an **Enterprise Data Warehouse**: Data Catalog, source models, **Data Vault 2.0**, **Business Vault**, **dimensional** models, quality, lineage, and the **EDW Journey** map. Version **1.2.0-SNAPSHOT** (latest release **1.1.0**) requires **Apache Hop 2.20.0** and **Java 21**.

**Hop 2.20.0 is required.** Hop **2.19.x** and earlier are **not** supported.

**Model once. Generate loads and consumption layers.** Sources live in the Hop **Data Catalog**; visual **`.hsm`**, **`.hdv`**, **`.hbv`**, and **`.hdm`** models drive workflow actions, optional **execution maps** (`.hem`), and **Hop Lineage Views** (`.hlv`).

This repository is the **build-the-warehouse** plugin in the [Data Hopper](https://data-hopper.com) family. **hopperShip** (run a Hop environment) and **hopperHarbor** (fleet control) are the online operations platform, made available separately. Copyright **i-Bridge bv**; licensed under Apache License 2.0. Not an Apache Software Foundation release. Support and services for this plugin and the online platform: [data-hopper.com](https://data-hopper.com).

## Tutorials

* [Hop Data Vault Tutorial - 1 - Creating your first data vault model](https://youtu.be/YRUwPdDyNDE)
* [Hop Data Vault Tutorial - 2 - Updating your data vault](https://www.youtube.com/watch?v=k64kxMmyA4U)

## Features

Full capability list with maturity labels: **[docs/feature-overview.adoc](docs/feature-overview.adoc)**  
Release notes: **[CHANGELOG.md](CHANGELOG.md)**

Highlights:

- **Data Catalog** — `DV_SOURCE` record definitions under `hop/{project}/sources`; catalog validation with proposals and acknowledgements
- **Catalog versions + schema gate** — tag source contracts, **Validate resource definitions** CI action, impact blast radius, Markdown/HTML reports
- **Source-to-target lineage** — field/table lineage with reason codes, Lineage tab, explainable DDL, catalog publish, drift gate, reverse browser ([docs](docs/source-to-target-lineage.adoc))
- **Hop Lineage View** — authorable `.hlv` over Marquez, an export folder, or local models; **Show lineage** from a table; OPS load-time overlay (not Marquez export duration) ([docs](docs/hop-lineage-view.adoc))
- **OpenLineage / Marquez export** — **Export data lineage** workflow action (folder + HTTP), physical location facets, dimension-alias symlinks ([docs](docs/openlineage-export.adoc))
- **Raw Data Vault** — `.hdv` modeler, Check model, Data Vault Update action, hybrid integration modes
- **Business Vault** — `.hbv` SCD2 (single and multi-satellite), PIT tables, Business Vault Update action
- **Dimensional modeler** — `.hdm` Kimball loads, Dimensional Publish/Update actions
- **Execution maps** — crawl workflows and models into `.hem` execution graphs
- **AI Help** — optional LLM advisory on models, pipelines, and workflows

![Edit Data Vault Model](docs/images/data-vault-model-dialog.png)

![Data Vault Update action](docs/images/action-data-vault-update.png)

![Customer 360 Business Vault model](docs/images/business-vault-model-customer-360.png)

## Documentation

Full index: **[docs/README.md](docs/README.md)**

`mvn package` also builds an HTML copy of the user guide into `target/generated-docs/` and ships it in the plugin zip at `plugins/misc/hopper-edw/docs/index.html`. Architecture diagrams are committed SVGs generated from PlantUML (`docs/diagrams/`).

| Audience | Document |
|----------|----------|
| Everyone (start here) | [`docs/architecture.adoc`](docs/architecture.adoc) then [`docs/getting-started-edw.adoc`](docs/getting-started-edw.adoc) |
| Guided training | [`docs/training/index.adoc`](docs/training/index.adoc) — walkthrough plus questionnaire, module 0 first |
| Feature list | [`docs/feature-overview.adoc`](docs/feature-overview.adoc) |
| Tour the sample | [`docs/getting-started-retail.adoc`](docs/getting-started-retail.adoc) |
| Windows 11 + WSL2 | [`docs/getting-started-retail-windows.adoc`](docs/getting-started-retail-windows.adoc) |
| AdventureWorks demo (SQL Server → Postgres) | [`docs/getting-started-adventureworks.adoc`](docs/getting-started-adventureworks.adoc) |
| Advanced fixtures | [`docs/getting-started-integration-tests.adoc`](docs/getting-started-integration-tests.adoc) |
| Managers / architects | [`docs/presentations/hop-data-vault-overview.md`](docs/presentations/hop-data-vault-overview.md) |

**Data Vault reference** (AsciiDoc under `docs/`):

| Document | Topic |
|----------|--------|
| [`docs/datavault-plugin.adoc`](docs/datavault-plugin.adoc) | Plugin overview, visual editor, workflows |
| [`docs/datavault-configuration.adoc`](docs/datavault-configuration.adoc) | Shared Data Vault configuration metadata |
| [`docs/dv-integration-modes.adoc`](docs/dv-integration-modes.adoc) | Hop managed / external / custom pipelines |
| [`docs/dv-hub.adoc`](docs/dv-hub.adoc) / [`dv-link.adoc`](docs/dv-link.adoc) / [`dv-satellite.adoc`](docs/dv-satellite.adoc) | Table metadata |
| [`docs/datavault-update-action.adoc`](docs/datavault-update-action.adoc) | Data Vault Update action |

**Business Vault reference:**

| Document | Topic |
|----------|--------|
| [`docs/business-vault-overview.adoc`](docs/business-vault-overview.adoc) | `.hbv` modeler and table types |
| [`docs/business-vault-scd2.adoc`](docs/business-vault-scd2.adoc) | SCD2 and multi-satellite merge |
| [`docs/business-vault-configuration.adoc`](docs/business-vault-configuration.adoc) | Embedded `.hbv` configuration |
| [`docs/business-vault-update-action.adoc`](docs/business-vault-update-action.adoc) | Business Vault Update action |

Also: [`docs/source-to-target-lineage.adoc`](docs/source-to-target-lineage.adoc), [`docs/hop-lineage-view.adoc`](docs/hop-lineage-view.adoc), [`docs/openlineage-export.adoc`](docs/openlineage-export.adoc), [`docs/resource-definition-validation.adoc`](docs/resource-definition-validation.adoc), [`docs/ai-advisory.md`](docs/ai-advisory.md), [`docs/datavault-source.adoc`](docs/datavault-source.adoc), [`docs/datavault-source-database.adoc`](docs/datavault-source-database.adoc), [`docs/record-definition-input.adoc`](docs/record-definition-input.adoc), [`docs/date-dimension-generator.adoc`](docs/date-dimension-generator.adoc).

Screenshots are in [`docs/images/`](docs/images/).

## Repository layout

| Folder | Purpose |
|--------|---------|
| [`integration-tests/`](integration-tests/) | Plugin regression suites and golden-dataset tests — see [integration-tests/PROJECT.md](integration-tests/PROJECT.md) |
| [`retail-example/`](retail-example/) | Full-stack retail demo (CSV → DV → BV → DM) — see [retail-example/README.md](retail-example/README.md) |
| [`scripts/`](scripts/) | Shared Docker runners (`run-hop.sh`, `run-postgres.sh`) and retail data generators |

### Integration tests

Register `integration-tests/` as a Hop project (name **`hopper-edw`** is fine). Configure **`CRM`** and **`Vault`** database connections, install the plugin, then:

```bash
./scripts/run-postgres.sh up
./scripts/run-hop.sh integration-tests tests/run-tests.hwf
```

Or from `integration-tests/`: `./run-tests.sh`

### Retail example demo

![Retail 360 Data Vault model](docs/images/data-vault-model-retail-example.png)

Register `retail-example/` as Hop project **`retail-example`**, then:

On Windows 11, Hop GUI runs on Windows and PostgreSQL and Marquez run in Ubuntu on WSL2: [docs/getting-started-retail-windows.adoc](docs/getting-started-retail-windows.adoc).

```bash
./scripts/run-postgres.sh up
./scripts/run-hop.sh retail-example workflows/run-retail-initial.hwf
./scripts/run-hop.sh retail-example workflows/run-retail-update.hwf   # repeat for monthly batches
```

## Building

```bash
mvn clean package
```

Artifacts:

- `target/hopper-edw-1.2.0-SNAPSHOT.jar`
- `target/hopper-edw-1.2.0-SNAPSHOT.zip` (ready-to-unzip plugin layout)

Maven coordinates from **0.10.0** onward: `org.hopper:hopper-edw`. Release **0.9.0** was published as `org.apache.hop:hop-datavault` and unpacked under `plugins/misc/datavault/`.

Published release artifacts for **1.1.0**:

- **GitHub:** [v1.1.0 release](https://github.com/ProjectDataHopper/hopper-edw/releases/tag/v1.1.0) — [hopper-edw-1.1.0.zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v1.1.0/hopper-edw-1.1.0.zip)
- **Nexus (Marketplace):** [hopper-edw-1.1.0.zip](https://repository.data-hopper.com/repository/hop-community-plugins/org/hopper/hopper-edw/1.1.0/hopper-edw-1.1.0.zip) (`org.hopper:hopper-edw:1.1.0`)

## Installation (external plugin)

1. Install **Apache Hop 2.20.0**.
2. Unzip the assembly zip into your Hop installation root (`$HOP_HOME`) so both `plugins/misc/hopper-edw/` and `lib/core/` (Jinjava) are updated. Copying only the plugin jar is not enough for Jinja SQL.
3. Restart Hop GUI.
4. New metadata types appear under **Metadata → EDW**. **Data Vault Update**, **Business Vault Update**, **Validate resource definitions**, **Export data lineage**, and **Update resource definition group** actions are available in workflows. `.hsm`, `.hdv`, `.hbv`, `.hdm`, and `.hlv` files open in Explorer tabs.

> **Upgrading from 1.1.0 or earlier:** The EDW data catalog connection metadata key was renamed from `data-catalog` to `edw-data-catalog` (issue #251) to avoid colliding with Apache Hop 2.21’s built-in `data-catalog` metadata type. In existing projects, move your EDW catalog connection files (such as `local-catalog.json` with the `FILE` backend) from `metadata/data-catalog/` to `metadata/edw-data-catalog/`. The JSON contents and all references by connection name stay unchanged.

### Hop Marketplace

On **Apache Hop 2.20.0**, import the repository definition ([`hop-marketplace-repo.yaml`](hop-marketplace-repo.yaml)). That registers hop-community-plugins and lists release **1.1.0** from [`hop-marketplace-catalog.yaml`](hop-marketplace-catalog.yaml). Applying the same URL installs the plugin and does not add it to the Marketplace Plugins tab.

**1. Import the repository** (from GitHub `main`, or a local clone of this file):

```bash
./hop marketplace repo import \
  https://raw.githubusercontent.com/ProjectDataHopper/hopper-edw/refs/heads/main/hop-marketplace-repo.yaml
```

```text
Updated repository 'data-hopper-community' → https://repository.data-hopper.com/repository/hop-community-plugins/ (browse enabled)
```

If you previously installed **0.9.0** as `hop-datavault`, remove `$HOP_HOME/plugins/misc/datavault` first so the old and new folders do not stack.

**2. Query** available plugins (filter for this one):

```bash
./hop marketplace query | grep -i hopper
```

```text
| hopper-edw                | 1.1.0           | Community     | data-hopper-community |           | 2026-11-10 | Apache Hop plugins to build an Enterprise Data Wareho... |
```

**3. Install** the plugin (latest release or continuous SNAPSHOT when published):

```bash
./hop marketplace install hopper-edw
```

```text
Resolved hopper-edw → org.hopper:hopper-edw:1.1.0 (prefer repo 'data-hopper-community')
… Marketplace - Downloading org.hopper:hopper-edw:1.1.0 from https://repository.data-hopper.com/repository/hop-community-plugins/…
… Marketplace - Installed org.hopper:hopper-edw:1.1.0. Restart Hop to load the plugin.
Plugin org.hopper:hopper-edw:1.1.0 installed under $HOP_HOME from repo 'data-hopper-community'. Restart Hop to load it.
```

You can also use **Tools → Marketplace…** in Hop GUI: import the repository on the **Repositories** tab, then install from the **Plugins** tab.

**Restart Hop** after install so the plugin registry reloads. This plugin requires **Hop 2.20.0**.

## Usage

Recommended build order (details: [`docs/getting-started-edw.adoc`](docs/getting-started-edw.adoc), pictures: [`docs/architecture.adoc`](docs/architecture.adoc)):

1. **Tools → Configure EDW setup...** — FILE catalog (`local-catalog`) and shared source / DV / BV / DM configurations.
2. Create a **source model** (`.hsm`), **Import schema**, then toolbar **Push to catalog** (`hop/{project}/sources`).
3. **Generate Data Vault…** from the `.hsm`. **Check model** on the `.hdv`.
4. Create a **Resource definition group**, list the `.hdv` (BV/DM can wait), set the default catalog connection.
5. Workflow **Update resource definition group**: update target structure, **Publish target tables to catalog**.
6. Add `.hbv` then `.hdm` to the **same** group and update again (layer order is always DV → BV → DM).

Single-model **Data Vault Update** / **Business Vault Update** / **Dimensional Update** still exist; prefer the group action once you have a group.

For multi-active satellites, set **`drivingKey`** (vault column) and **`drivingKeySourceField`** (source column). For scheduled partial loads, tag sources with **`group`** and set **`recordSourceGroup`** on the update action.

For load end dating, enable **`useLoadEndDate`** in the model configuration and set **`loadEndDateField`** (e.g. `x_load_end_ts`). Current satellite rows are those where the end-date column is null:

```sql
SELECT * FROM sat_customer WHERE x_load_end_ts IS NULL
```

## Common Data Vault 2.0 options included

- Hashing: MD5 / SHA1 / SHA256 / SHA512
- HEX (default), String, or Binary hash keys (Binary sorting fixed in Hop 2.19.0 — [issue 7346](https://github.com/apache/hop/issues/7346))
- Execution information to a database (e.g. OPS `hop_executions`) via Hop run configuration / execution info location (Hop 2.19.0+)
- Trimming + casing normalization
- Delimiter + null placeholder
- Unknown and invalid sentinel record handling
- Column naming conventions (load timestamp, record source)
- Hashdiff vs **load end date** satellite patterns
- Multi-active satellites via driving keys
- Record source groups for partial model updates

## Roadmap / releases

**Shipped in 1.1.0:** EDW workflow action dialogs open again in Hop GUI. Hop Web read-only roles can open table properties. The retail ASN catalog seed keeps a fresh initial load off the schema gate. See [CHANGELOG.md](CHANGELOG.md).

**Shipped in 1.0.0:** first stable release, aligned with Apache Hop **2.20.0**. Semantic layer and Hopper presentations are available. See [CHANGELOG.md](CHANGELOG.md).

**Shipped in 0.16.0:** a dimensional model service exposes a `.hdm` as a masked `jdbc:hop-hsm:` schema with query audit; lineage cards; crosstab selections and page format; the architecture poster adds Hop JDBC clients. See [CHANGELOG.md](CHANGELOG.md).

**Shipped in 0.15.0:** search inside model files; the Data Vault AI advisor includes catalog sources and can apply a suggested model; refreshed documentation screenshots, including modeling a vault from catalog sources (#213). See [CHANGELOG.md](CHANGELOG.md).

**Shipped in 0.14.0:** EDW Journey opens on the architecture poster (#209); row previews use Hop's Show rows dialog; the dimensional AI advisor no longer freezes Hop; Windows 11 guide for the retail example on WSL2 (#210). See [CHANGELOG.md](CHANGELOG.md).

**Shipped in 0.13.0:** drawn EDW icons and a factless-fact icon; training modules 0–8 (#206); hidden source cards (#208); SQL Server relationship profile; EDW component explorer (#190). See [CHANGELOG.md](CHANGELOG.md).

**Shipped in 0.12.0:** operational analytics from the OPS database (#195); source-model browse and stress/force layout (#197); lookup indexes on load keys (#204); Type 1 skip-unchanged loads (#201); fact dimension-join copies (#194); catalog connection and data-type mapping editors (#202); target-table preview from the named configuration (#205); quieter DDL logging (#199). See [CHANGELOG.md](CHANGELOG.md).

**Shipped in 0.11.0:** Apache Hop **2.20.0-SNAPSHOT**; source masking (#191); semantic layer (`.hsl`) and fact crosstabs (#185); split generated Data Vault files (#184); synthetic data (#187); AdventureWorks sample (#180); Kimball bus matrix (#177); target-table preview in Database Workbench (#189); Hopper presentations, Performance and Gantt charts (#170); diagram export. See [CHANGELOG.md](CHANGELOG.md).

**Shipped in 0.10.0:** product rebrand to **Data Hopper EDW** (`org.hopper:hopper-edw`, `plugins/misc/hopper-edw/`); **Generate project documentation** (#25); BV SCD2 calculations / SQL Expression (#150), hub business keys (#153), hash-key partitions (#141), parent hub on canvas; Jinja/dbt import (#72); target type mappings (#127); dialog Help HTML (#133); read-only existing vault. See [CHANGELOG.md](CHANGELOG.md).

**Shipped in 0.9.0:** shared model configuration and **Configure EDW setup** (#126); generate a Data Vault from a source model (#125); optional orphan handling (#77); Hop Lineage View (`.hlv`, #79) including Hop Web; first-time **architecture** / **getting-started EDW** docs and plugin HTML; CSV satellite hash and SQL Server live-schema fixes.

**Shipped in 0.8.0:** **Free SQL** over source models (Calcite, #117) + **Source model SQL** transform + Hop Server **`jdbc:hop-hsm:`** thin client for DBeaver; **pipeline sources** on `.hsm` (#116); **Source JSON** / shipment path (#114); **metadata harvesting** (#112); RDG load-overview reporting.

**Shipped in 0.7.0:** optional **load cycle ID** (#111); **composite hub business keys** (VaultSpeed-style multi-part → one BK column); optional satellite **record-source column** omit; AI file-schema pack; catalog/model-check and GUI polish (MODELS export, Open in catalog, resource-group editor performance).

**Shipped in 0.6.0:** **Reference tables** (#110); **linked tables** rename (`TABLE_REFERENCE` → `LINKED_TABLE`); source modeler (`.hsm`) and composite feeds (#105); project search (#106); Draw.io architecture export (#104); hub aliases (#103); cross-engine ORDER BY COLLATE fix (#108); Hop **2.19.0** requirement.

**Shipped in 0.5.0:** OpenLineage / Marquez export (**Export data lineage** action, physical `dataSource` / `hop_location` facets, dimension-alias symlinks); optional primary and foreign keys in model DDL; resource-definition validation with catalog-safe multi-layer length remediation and catalog version tags UI; portable model/execution-map paths; dark-mode note fills.

**Shipped in 0.4.0:** source-to-target lineage (table + field, reason codes), Lineage tab and reverse browser, explainable DDL, catalog lineage publish, lineage drift gate; transactional link dependent child keys; separate DV/BV target databases for incremental SCD2/PIT; SQL Server multi-byte VARCHAR expansion; pipeline wall-clock metrics.

**Shipped in 0.3.0 preview:** catalog version tags, schema impact simulation, **Validate resource definitions** CI/CD gate (compare modes, failure severity, Markdown/HTML reports, downstream impact), retail `work/` runtime tree, schema-gate docs and screenshots.

**Also shipped (0.2.x line):** dimensional modeler, execution maps, catalog-first sources, data quality rules and gates, multi-DB integration hardening, incremental Business Vault SCD2, primary-key import/detection, SQL Server / Unicode EDW hardening.

**Planned:** BV naming rules engine, additional source types, automated execution with dependency resolution.

## Contributing & Model Context Protocol (MCP) Server

We welcome contributions! To make contributing with AI coding assistants (Claude Desktop, Cursor, Antigravity, VS Code, Goose) seamless, we provide a public **Model Context Protocol (MCP)** server hosted on our sandbox:

- **Public Endpoint**: `https://mcp.data-hopper.com/mcp`
- **Configuration**: Standard [`.mcp.json`](.mcp.json) and [`.cursor/mcp.json`](.cursor/mcp.json) files are included in the repository.
- **Capabilities**:
  - Architectural rules enforcement (HopVfs, grouped GuiCompositeWidgets, Lombok, i18n escaping).
  - Validation schemas, anti-patterns, and sample references for `.hdv`, `.hbv`, `.hdm`, `.hsm`, `.hsl`, `.hem`, and `.hlv`.
  - Searchable documentation and Hop plugin/dialog catalog.
  - Safe read-only Cypher graph queries over the project knowledge base.

See **[CLAUDE.md](CLAUDE.md)** and **[mcp/README.md](mcp/README.md)** for detailed developer guidance.