# Changelog

All notable changes to Data Hopper EDW (formerly hop-datavault) are documented in this file.

## [Unreleased]

### Data catalog metadata key (issue #251)

- Renamed `DataCatalogMeta`’s `@HopMetadata` key from `data-catalog` to `edw-data-catalog` so it no longer collides with Apache Hop 2.21’s built-in `data-catalog` metadata type. Existing projects must move their EDW `FILE` catalog connection files from `metadata/data-catalog/` to `metadata/edw-data-catalog/` (file contents and connection-name references are unchanged).

## [1.1.0] — 2026-11-10

Requires **Apache Hop 2.20.0** and **Java 21**.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v1.1.0/hopper-edw-1.1.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/hopper/hopper-edw/1.1.0/hopper-edw-1.1.0.zip) (`org.hopper:hopper-edw:1.1.0`)

### Action dialogs

- Double-clicking an EDW workflow action opens its dialog in Hop GUI. The dialog constructor is `(Shell, IAction, WorkflowMeta, IVariables)`, the signature Hop calls. The previous concrete-action constructor did not match the action instance, so every EDW action dialog failed to open.

### Read-only table properties (issue #245)

- A Hop Web `readonly` or `operator` user can open table properties in the source, Data Vault, Business Vault, and dimensional modelers. The dialog is read-only: OK is disabled and the model is not changed. Admin and user dialogs stay editable.

### Retail ASN catalog seed

- The seeded `asn-package-lines` catalog contract stores the pipeline card lengths and the `premodel-defaults` string length (2000). A fresh Hop Web initial load no longer fails the schema gate with `FIELD_TYPE_CHANGED` for blank expected lengths. Bootstrap refreshes the three model feeds from fixtures on each run.

## [1.0.0] — 2026-11-02

Requires **Apache Hop 2.20.0** and **Java 21**.

First stable release. It matches Apache Hop 2.20.0.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v1.0.0/hopper-edw-1.0.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/hopper/hopper-edw/1.0.0/hopper-edw-1.0.0.zip) (`org.hopper:hopper-edw:1.0.0`)

### Presentation engine 1.0.0

- Dashboards, the Performance chart, and the Gantt chart use `hopper-presentation-core` and `hopper-presentation-swt` **1.0.0**.

### Hop Web modeler context menus (issue #239)

- Left-click context menus on source, Data Vault, Business Vault, dimensional, and execution-map canvases open again in Hop Web. Those actions are registered on a plain plugin with a no-arg constructor, the same pattern as lineage view, instead of on the graph widget.

### Hop Web documentation

- Component explorer screenshots load through the documentation handler. Paths the page builds in script (`../images/…`) are rewritten to the same handler URLs as ordinary image links, so Hop Web no longer requests them from `/images/`.
- PlantUML sources linked from generated documentation (`.puml`) are served as plain text. The documentation handler allow-list includes them. The explorer document view serves them through Apache Hop's explorer-file servlet, which allows the same extension.

### Configure EDW setup prompt (issue #238)

- **Configuration → Hopper EDW → Offer to configure EDW setup when opening a model** controls the automatic prompt. It is off by default, so new Hop Web users are not shown the dialog on a project that is already set up. **Tools → Configure EDW setup…** still opens the dialog. **Do not show this message again** turns the same option off.

### Dimensional source load strategy (issue #236)

- A fact or dimension has a **Source load strategy** on the Source tab. The default, **Initial / Reload**, reads the full source on every run and does not truncate the target. **Incremental** reads rows after a baseline: `MAX` of a target column, or a sentinel when the table is missing or empty. A table that already has rows but an empty baseline fails instead of appending a second full copy.
- The same baseline is passed as Hop variables (`'${DM_LOAD_FROM}'`, `'${DM_LOAD_MODE}'`, `'${DM_LOAD_TO}'`) or as Table Input JDBC parameters (`{DmLoadFrom}` bound as a timestamp), or both. A source pipeline receives the variables. JDBC parameters apply to a generated SQL Table Input.
- Retail `f_orders` is incremental. Its SQL keeps `so.x_load_ts > {DmLoadFrom}` and stores that timestamp in `source_load_ts`. **Initial / Load** and **Incremental with late arriving** are reserved and are rejected by Check model and Dimensional Update.

### Logging (issue #237)

- A workflow run's log level is passed to the generated update workflows and pipelines started by a resource-group, Data Vault, Business Vault, or dimensional update. The Data Vault configuration execution log level applies only when that update has no parent workflow.

### Retail execution info

- The retail source-table pipeline skips `hop_executions`, so the demo drop and create does not remove the execution-info table.
- The retail and AdventureWorks OPS scripts add `project_id` and `state_json` to `hop_executions` when those columns are missing, and index `project_id`. Hop probes those columns on every pipeline.

### Retail incremental update

- `f_orders` does not preload `d_order` or `d_customer`. After a few years of monthly updates, about 70,000 fact rows, those loads still finish in about one second. The retail tour shows the load-duration pane.

## [0.16.0] — 2026-10-23

Requires **Apache Hop 2.20.0-SNAPSHOT** and **Java 21**.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v0.16.0/hopper-edw-0.16.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/hopper/hopper-edw/0.16.0/hopper-edw-0.16.0.zip) (`org.hopper:hopper-edw:0.16.0`)

### Dimensional model service (issue #223)

- A **Dimensional model service** publishes a `.hdm` as a JDBC schema on the existing Hop Server virtual database (`jdbc:hop-hsm:`), next to each Source model service. Facts, dimensions, bridges, junk dimensions, and conformed aliases are tables. `SELECT` is pushed to the dimensional warehouse. `SELECT *` returns modeled columns. `getImportedKeys` exposes fact-to-dimension roles, including two roles against one date dimension. The in-process driver (`jdbc:hop-hsm:embedded` and `jdbc:hop-hsm:service=<name>`) lists and queries those schemas as well, with the same masking and audit behavior.
- A schema-qualified query such as `SELECT * FROM f_orders.d_customer` runs on that service even when the open connection's default schema is a different source or dimensional service. Hop's database explorer preview uses that form. A bare table name stays on the connection schema.
- A **Masking pattern** on a dimension attribute, natural key, measure, or degenerate dimension is applied with Mask fields before the rows leave the server. **Safe** (the default) allows that column only as a bare select item and rejects filters, joins, grouping, ordering, and expressions on it. **Display** pushes the statement down and masks the result cells. **Preview masked rows** shows that projection in Hop.
- **Audit queries** writes one row per attempt, including rejected statements, to `edw_dimensional_query_audit`. The editor button creates the table. Literals in the logged SQL are redacted unless verbatim storage is turned on. When auditing is enabled and the insert fails, the client receives no rows. **Allowed users** limits the schema to named Hop Server users.
- The architecture poster adds **Hop JDBC clients** above **Hopper presentations**, with a **Masking** arrow from the dimensional model. The component explorer card explains the service, the Safe and Display policies, and the audit table. The EDW Journey poster uses the same drawing. The explorer is on the **Start here** table of the shipped documentation, so **Help → EDW documentation** opens it.

### Lineage view cards (issue #217)

- Lineage cards have rounder corners and a logo for the job or the table type (hub, link, satellite, dimension, fact, source, and the other modeled types). A dataset with no table type of its own uses the producing job's type when the names match, so **Open model** is available on that card. A chevron on the card compacts it to the logo. **Collapse all** and **Expand all** on the toolbar do that for every node. Those choices are kept for the session and are not written into the `.hlv`.
- Clicking a node name refreshes the details pane for every card. Clicking the icon or the rest of the card opens the same action dialog: **Open model**, **Open table** or **Open source**, **Open in catalog**, **Preview rows**, and **Show update pipeline** when that action applies to the node. A job and the dataset it writes share those actions. The dialog does not call Marquez on the click. A dataset borrows the writing job's `hop_export` from the graph already on screen. Job facets that were missing are read once, in the background, from the run id that came with the graph. A click does not download the dataset document.

### Crosstab dimension values (issue #222)

- A crosstab can omit dimension combinations that have no data. **Only available dimension values?** on the crosstab component drops a row such as 2025-03 when that month has no facts, even if March exists for another year. The same rule applies to columns. Presentations from the semantic layer and the fact crosstab editor turn the option on. A hand-authored crosstab keeps the full grid until the option is checked.

### Resource definition validation

- **Validate sources** compares a satellite attribute that has no length using the source card's data type mapping. A pipeline String with no length that `premodel-defaults` maps to 2000 is not a blocking narrower-than-catalog error. An explicit shorter attribute length still is.

### Semantic layer presentations (issue #221)

- Dimension and fact columns in the crosstab editor have horizontal and vertical alignment lists. Facts keep an editable aggregation list (`SUM`, `COUNT`, or `AVERAGE`) and a **Totals** choice. **Swap dimensions** exchanges the horizontal and vertical lists. The same alignment, aggregation, and totals choices are edited on each attribute and measure in the semantic layer and stored on a saved selection.
- **Groups** stays optional. With no group fields the page is one crosstab or one table. With group fields, that component repeats once per group value.
- When either axis is empty, **Show** draws a table of the group fields, the selected dimensions, and the facts. Both axes still draw a crosstab. A table average is SQL `AVG`. A crosstab average stays a sum plus a weight count so the pivot can roll up.
- Crosstab axes, table columns, and group labels use the semantic-layer format mask. A date such as `full_date` with mask `yyyy-MM-dd` is formatted in the query (`to_char` / `DATE_FORMAT` / `FORMAT` / `TO_VARCHAR`), so the group label and the nested crosstab see the same text.
- The crosstab editor has a **Page format** list under the totals checkboxes. Choose **Landscape** (the default) or **Portrait**. The choice is stored with a saved selection.
- **Create presentation...** opens an empty crosstab. The semantic layer tree has a toolbar to create, open, delete, and rename selections. Double-click a selection to open it. Open, delete, and rename are enabled only when a selection is selected.
- The crosstab editor shows the selection name at the top. Save, save as, and rename are toolbar icons. Save keeps the current name. The bottom **Save selection** button is gone.
- **Show** leaves the crosstab editor open. Closing the presentation viewer returns to that editor.
- Source columns and tables can be dragged onto the four crosstab zones. Double-click a source table to expand or collapse its columns.

### Configuration perspective label (issue #220)

- The Hop configuration perspective tab is **Hopper EDW**. It was labeled Data Vault 2.0.

### Component explorer in the documentation (issue #219)

- The generated documentation index lists the component explorer. The HTML page already ships under `presentations/` in the plugin docs.

### Documentation icon (issue #218)

- Generated HTML pages and the component explorer use the EDW logo as the browser tab icon.

### Model metrics panel (issue #216)

- **Configuration → Hopper EDW → Load runs shown in the model metrics panel** sets how many recent executions that panel lists. The default stays 20.

### Target type mapping editor (issue #215)

- The Rules table packs each column to its header and cell text when the editor opens.

### Source model save (issue #214)

- Saving an open source model writes the current file. Undo keeps the file path on source, dimensional, execution map, and lineage documents, so Save does not ask for a filename again.

## [0.15.0] — 2026-10-20

Requires **Apache Hop 2.20.0-SNAPSHOT** and **Java 21**.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v0.15.0/hopper-edw-0.15.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/hopper/hopper-edw/0.15.0/hopper-edw-0.15.0.zip) (`org.hopper:hopper-edw:0.15.0`)

### Search in models

- Search finds table names, record sources, columns, and other nested text in Data Vault, source, Business Vault, and dimensional models. Matching the model file name still works.

### Data Vault AI advisor

- A question on the model open in the modeler no longer fails because the advisor and the modeler load the plugin separately. Source model and Business Vault questions use the same path.
- **Include catalog sources** and **Select…** list the project's `DV_SOURCE` records. Sources on the **Coach** panel are listed first. The question includes each selected source's fields, Hop types, lengths, and key positions. With nothing selected, the Coach list is used.
- **Review proposed changes** opens on an empty model that has a Data Vault configuration. Apply hubs first. Links and satellites that name a hub stay blocked until that hub is on the model. A later review can apply them. Accept writes the changes back onto the open model.

### Documentation screenshots (issue #213)

- Guides, training modules, and the component explorer use refreshed Hop GUI screenshots, including the Data Vault configuration editor tabs and the Business Vault SCD2 dialog tabs.
- `docs/ai-advisory.md` and training module 8 show suggesting a Data Vault from catalog sources on `retail-example/test/ai-modeling-test.hdv`, from the question through review to the canvas.
- The DBeaver driver list for **Apache Hop Source Model** is in the source modeler JDBC section.

## [0.14.0] — 2026-10-20

Requires **Apache Hop 2.20.0-SNAPSHOT** and **Java 21**.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v0.14.0/hopper-edw-0.14.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/hopper/hopper-edw/0.14.0/hopper-edw-0.14.0.zip) (`org.hopper:hopper-edw:0.14.0`)

### Retail example on Windows 11 (issue #210)

- `docs/getting-started-retail-windows.adoc` explains Hop GUI on Windows 11 with PostgreSQL and Marquez in Ubuntu on WSL2. A Hop environment named `retail-wsl` points `DB_HOST` and the Marquez URLs at the Ubuntu address. From that environment, run `workflows/run-retail-initial.hwf` and `workflows/run-retail-update.hwf`.

### Dimensional model AI advisor

- Asking a question or choosing **Show what is sent** no longer freezes Hop. The prompt records a dimension alias and the file it points at, and does not open that file. Metrics and execution info cannot block the window.

### Row previews

- Row previews use Apache Hop's Show rows dialog. A long or multi-line cell stays complete for copy and find, the column header can filter rows, and hovering a cell shows its name, type, length, precision, and origin. The header includes the row count. Hash-key columns stay hexadecimal unless `HOP_BINARY_FIELDS_AVOID_HEX_PREVIEW` is set.

### EDW Journey architecture poster (issue #209)

- Opening the EDW Journey, or selecting the resource definition group, shows the architecture poster with a status mark on each block that has a project or OPS signal. Clicking a block opens a Hopper presentation: trends when history exists, and tables whose rows open the source, Data Vault, Business Vault, dimensional model, catalog record, or the existing harvest, validate, lineage, and operational-analytics dialogs.
- A presentation link uses `hop-edw://`. A table cell click carries every field of the row, including columns the table does not display, and an Open link can substitute `{field}` from that row.
- The dashboard under the poster uses the report viewer (zoom, fit width, export) and stays in the light poster palette even when Hop is dark. The report toolbar sits at the top of that panel. Charts keep a fixed height. Tables and titles size to their content and sit beside or under the previous block. A Float icon on that toolbar opens the same presentation in its own window.
- The wave-board chart of models in the latest wave draws category labels at −25° so long names stay apart. Clicking a bar opens that model. A name that exists in more than one layer is labeled with the layer.
- Date labels on the horizontal axis of Journey charts, such as wave duration, are drawn at −25° so stamps like 10-19 22:17 stay apart.

## [0.13.0] — 2026-10-17

Requires **Apache Hop 2.20.0-SNAPSHOT** and **Java 21**.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v0.13.0/hopper-edw-0.13.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/hopper/hopper-edw/0.13.0/hopper-edw-0.13.0.zip) (`org.hopper:hopper-edw:0.13.0`)

### EDW icons

- Canvas, file-type, and metadata icons are drawn pictures instead of letters on colored squares. They stay readable at toolbar size in light and dark mode. Hub, link, satellite, and reference tiles keep their colors and add a letter badge. Model files (`.hsm`, `.hdv`, `.hbv`, `.hdm`, `.hem`) share one page style. A factless fact uses its own icon instead of the fact icon.

### Training modules (issue #206)

- **docs/training/**: guided modules 0–8 (orientation, installation and EDW setup, catalog and source models, raw Data Vault, loading and resource definition groups, Business Vault, dimensional models, lineage/quality/operations, and optional AI help and the MCP server). Each module is a walkthrough plus a questionnaire. The pages ship in the offline HTML documentation (`plugins/misc/hopper-edw/docs/training/`) and are linked from the documentation index. The questionnaire widget (`quiz.js` / `quiz.css`) marks answers with explanations, scores the page, copies a text summary to the clipboard, and raises `edw-quiz-complete` for a future host site.

### Hidden source cards (issue #208)

- A source table, query, JSON extraction, masking card, or pipeline feed can be marked **Hidden** on its General tab. The source modeler prints `hidden` in the bottom-right corner of the tile. JDBC clients (`jdbc:hop-hsm:` and the Hop Server source-model service) leave the card out of table and column metadata, and a `SELECT` of its name fails. Masking, JSON, queries, catalog publish, and vault loads can still use a hidden parent.

### Relationship profile on SQL Server

- **Profile** on a source-model relationship names the derived-table column (`SELECT 1 AS dup`) in the parent-key uniqueness check. SQL Server accepts the statement. Other engines are unchanged.

### EDW component explorer (issue #190)

- `docs/presentations/edw-component-explorer.html` is an interactive companion to the overview poster. Click a block to see the layer, the model, screenshots, and the docs behind it.

## [0.12.0] — 2026-10-15

Requires **Apache Hop 2.20.0-SNAPSHOT** and **Java 21**.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v0.12.0/hopper-edw-0.12.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/hopper/hopper-edw/0.12.0/hopper-edw-0.12.0.zip) (`org.hopper:hopper-edw:0.12.0`)

### Modeler context dialog

- Opening a context dialog in the source, Data Vault, Business Vault, or dimensional modeler drops the mouse-button and drag state first. Moving the pointer outside the dialog no longer drags the clicked table or card.

### Target table preview (issue #205)

- **Preview target table** loads the target database from the configuration named on the model. A dimensional model that stores only `configurationName`, such as a fact model, opens that connection in the Database Workbench. Data Vault and Business Vault previews resolve their named configuration the same way.
- Undo and redo bind the metadata provider on the restored model, so the named configuration stays available after the model is reloaded from its snapshot.

### Source model configuration (issue #202)

- **Catalog connection** on a source model configuration is a dropdown of project data catalog connections. The stored value is still the connection name.
- **Default data type mappings** has **Select** and **Edit** to the right of the field, on **Edit model** and on the source model configuration metadata editor. **Select** replaces the field with existing profiles. **Edit** opens the profile named in the field, asks which one to edit when several names are listed, and creates a profile when the field is empty.

### Lookup indexes (issue #204)

- Target DDL now adds a non-unique index on the columns a load looks up, and on the logical key when primary-key DDL is off. A Type 1 date dimension such as `d_date` is indexed on `date_key`. Versioned dimensions are indexed on the natural keys plus `date_from`, and on the surrogate key when that column is not already the primary key. Junk dimensions keep the hash-key index, or an index on the junk key fields when there is no hash column. Bridges and accumulating-snapshot facts are indexed on their upsert keys.
- Data Vault satellites are indexed on parent hash, driving key, and load date, including when load-end-date is off. Hubs, links, and reference tables are indexed on their key when primary-key DDL does not already cover it. Business Vault identity maps, SCD2 tables, PIT tables, and bridges get the same treatment. Business SQL tables are unchanged.
- Run **Update target database structure** to add the index on a table that already exists. Creating a missing table also creates its index. Snowflake is skipped. Insert-only fact foreign keys are not indexed.

### Date dimension load (issue #201)

- A pure Type 1 dimension can use **Type 1 — skip unchanged** on the General tab. The generated load compares the source with the dimension table using Merge rows (diff) and sends only new and changed rows to Insert/Update. **Type 1 — overwrite** remains the default. **Add date dimension** selects skip unchanged. The load timestamp is not part of the comparison.

### Source model browse and relationship layout (issue #197)

- **Browse** on the source-model toolbar centers one table, query, JSON, pipeline, or masking card and places its neighbors on a ring. Depth 2 adds an outer ring. Click a neighbor to walk. Escape restores the previous scroll and zoom. Saved positions are unchanged.
- Graph layout offers **Stress** and **Force-directed** in addition to layered Sugiyama and rectangle packing. A source model opens the dialog on Stress when the saved default is still Layered. The layout includes every canvas card, uses the painted card size, and separates overlapping rectangles after Stress or Force.

### Resource group load metrics (issue #198)

- Refreshing the resource-group load metrics dialog updates the **This run** grid and the detail text in place. A refresh no longer changes the selected row or moves the table or the detail text back to the top.

### DDL execution logging (issue #199)

- Data Vault, Business Vault, and dimensional updates log `Executing DDL on target database` once at Basic. Each statement is logged at Detailed and names the table.

### Operational analytics (issue #195)

- **Create operational analytics...** on the EDW Journey toolbar and under **Tools** generates a source model, raw Data Vault, Business Vault, dimensional model, semantic layer, bus catalog, and two load workflows from the OPS database. The OPS tables have primary keys and no foreign keys; the generator adds the logical relationships and six conformed-key queries. `hop_executions` is optional and is not treated as `workflow_execution_id`.
- Business Vault views `bv_load_run_duration` and `bv_model_latest_load`, plus bridge `bv_workflow_models`, are created in schema `ops_bv`. Duration SQL follows the target database (Postgres `EXTRACT`, MySQL/SingleStore `TIMESTAMPDIFF`, SQL Server `DATEDIFF_BIG`, Snowflake `DATEDIFF`).
- The star keeps twelve facts (`f_pipeline_load` through `f_harvest_change`), each in its own `.hdm`. Conformed dimensions, including `dim_date`, are in `ops-analytics-dimensions.hdm`. Fact files alias that file. Type 1 dimensions project the vault load date as `load_dt`. Fact SQL includes degenerate run keys stored on a parent hub, including a source column whose name differs from the hub business key (`load_run_id` from `run_id`). Named selections: `pipeline-duration-by-day`, `model-load-trend`, `quality-findings-by-severity`.
- `ops-analytics-initial` creates the analytics tables. `ops-analytics-incremental` does not. Data Vault and Business Vault loads stay hash-diff. Dimensional facts insert on every run. The load does not publish metrics back into OPS.
- The analytics update publishes `ops-analytics.hsm` into the project sources catalog before the load, so feeds such as `load_run` and `transform` exist in `local-catalog`.
- Operational analytics model check accepts a one-hub link that has a dependent child key. Composite hub keys (`dim_transform`, `dim_model`) are one concatenated natural key. Facts without numeric satellite columns get a `row_count` measure and source SQL.
- The operational analytics incremental load creates Data Vault tables that are not in the target database yet. It does not alter tables that already exist. The initial load still applies CREATE and ALTER.
- Retail operational analytics stores Data Vault, Business Vault, and dimensional tables in PostgreSQL database `test_ops_analytics` (connection `OpsAnalytics`). `./scripts/run-postgres.sh up` creates the database and schema `ops_bv`. `retail-example/sql/create-ops-analytics.sql` creates the schema.
- A Business Vault bridge query resolves `{{ ref() }}` to table names before Table Input runs, so `{...}` is not treated as a JDBC parameter.
- A Business Vault bridge is created in its schema, such as `ops_bv.bv_workflow_models`, and the incremental load creates that table when it is missing.
- The incremental operational analytics load also creates missing dimensional tables, such as `d_date` and `d_model`, and does not alter tables that already exist.
- Generated pipeline SQL keeps a `--` comment intact when the comment contains words such as `from`, so a draft dimension query stays valid.
- Fact loads resolve a Type 1 dimension key with Database Lookup. Dimension Lookup stays on dimensions that store a date range.
- **Create operational analytics** asks for the pipeline and workflow run configurations used to update the models. The defaults, `ops-analytics-pipeline` and `ops-analytics-workflow`, have no data profile and write execution information to the file location `ops-analytics-executions` instead of the OPS executions table.
- A link loaded from a source-model query, such as `lnk_transform`, receives its hub-key mapping when the update pipeline is generated.
- The retail project ships the generated stack under `retail-example/models/ops-analytics/` with all three targets on connection `Vault`. `run-retail-initial` and `run-retail-update` call the incremental workflow after the model update. An analytics failure continues the retail load. Docs: [docs/ops-analytics.adoc](docs/ops-analytics.adoc).

### Retail initial order wave (issue #192)

- The retail initial load emits the same number of orders as a monthly update (`max(50, ORDERS/100)`, 1,000 when `ORDERS` is 100,000). Order lines, shipment events, order reps, and ASN lines follow that order count. Customer, product, and warehouse opening populations are unchanged. Later order ids still start at `ORDERS+1`.

### Fact dimension lookup copies (issue #194)

- The fact **Dimension joins** tab has a **Copies** column. Empty means one copy of the generated Dimension Lookup, or of the date-key transforms when the join truncates to a date key. A variable expression is stored on that transform and resolved when the update pipeline runs. Date joins that use different copy counts are generated as separate transforms. Skipped lookups ignore the value.

## [0.11.0] — 2026-10-04

Requires **Apache Hop 2.20.0-SNAPSHOT** and **Java 21**.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v0.11.0/hopper-edw-0.11.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/hopper/hopper-edw/0.11.0/hopper-edw-0.11.0.zip) (`org.hopper:hopper-edw:0.11.0`)

### Source model data masking (issue #191)

- A **Source masking** card on a `.hsm` is a virtual table over a parent feed. It stores field-to-pattern names. Pattern definitions stay in Hop **Masking pattern** metadata and are applied by the **Mask fields** transform.
- The card is a JDBC view (`jdbc:hop-hsm:`), a catalog `MASKING` feed, and a Data Vault source type. Business Vault and dimensional SQL that select the card, and record-definition loads of the published feed, run the same pipeline. The parent card stays available.
- A primary key with storage `NONE`, `SET_NULL`, or `SET_EMPTY` is a check warning. A `DATABASE` pattern stores the original value. Docs: [docs/help/source-masking-dialog.adoc](docs/help/source-masking-dialog.adoc).

### Preview target table actions in Database Workbench (issue #189)

- Added **Preview target table** context actions on tables in Data Vault (`.hdv`), Business Vault (`.hbv`), and Dimensional (`.hdm`) model canvases.
- Instead of opening in a flat rows dialog, table and query previews generate dialect-limited queries (`SELECT * FROM <table> LIMIT 1000` or dialect equivalent) and open in Hop's floating Database Perspective SQL workbench editor (`DatabaseWorkbenchDialog.openSql`), enabling data engineers to inspect, modify, and test queries.
- Replaced table and SQL preview dialogs with Database Workbench across Source Model table and query previews (`HopGuiSourceTableDialog`, `HopGuiSourceQueryDialog`, `HopGuiSourceModelGraph`), dimensional and business vault source SQL previews (`DmSourceSqlGuiSupport`), and Data Catalog record definitions backed by physical database tables (`RecordDefinitionPreviewRunner`).

### Split generated Data Vault models (issue #184)

- **Generate Data Vault…** can write one `.hdv` per hub (plus its satellites), one per link (plus link satellites and cross-model hub aliases), and one per reference table. Choose the output folder, an optional file-name prefix, and whether an existing file is skipped or replaced. A project Data Vault model naming scheme (`edw-dv-model`) formats the file names when one exists. Load hub and reference files before link files, and add the files to the resource definition group before a group update. Docs: [docs/generating-data-vault-from-source-model.adoc](docs/generating-data-vault-from-source-model.adoc).

### Retail work tree without Python bootstrap

- Initial setup runs `retail-example/workflows/bootstrap-retail-work.hwf` instead of `bootstrap-retail-work.py`. The workflow creates `work/reports`, `work/execution-maps`, `work/metrics`, and the catalog sources folder, copies E2E catalog JSON from `fixtures/catalog-sources/` (model feeds are copied only when missing), and copies `fixtures/schema-gate-baseline/` into `work/edw-catalog/catalog-versions/` when `versions.json` is not already there.

### Synthetic data transform (issue #187)

- New **Synthetic data** input transform generates seeded rows (sequences, choices, ranges, templates, parent/child paths, unique pairs, optional nested XML). Retail initial and update workflows run `retail-example/pipelines/generate-retail-data.hpl` instead of `generate-retail-data.py`. Output keeps the same file names and columns; it is not byte-identical to the old Python random stream. Docs: [docs/synthetic-data.adoc](docs/synthetic-data.adoc).

### Semantic layer (`.hsl`)

- New consumption model file `.hsl`: entities, attributes, measures (default numeric format masks), relationships, and named selections. **Select dimensional model...** in the tree editor binds a `.hdm` (several `.hsl` files may share one model) and **Create presentation...** opens the fact crosstab from that layer. Calcite compiles a structured selection to warehouse SQL. The fact crosstab **Save selection** / **Open selection** persist layout on the current `.hsl`; presentations use measure format masks (avoids `123.449999999999`). Docs: [docs/semantic-layer.adoc](docs/semantic-layer.adoc).

### Fact-table crosstab presentation (issue #185)

- Right-click a fact (or factless / snapshot / aggregate) on a `.hdm` canvas → **Create presentation…**. The crosstab editor assigns source columns to groups, horizontal dimensions, vertical dimensions, and facts/KPIs (with aggregations and optional totals). **SQL** opens the generated join (LIMIT/TOP 1000) in the database explorer. **Show** generates an isolated Hopper presentation (database connection + star-join SQL connector + crosstab, or group/composite when grouped) and opens the viewer with zoom, paging, export, refresh, and **Edit crosstab…**. Nothing is stored in the Hop project. Help: [docs/help/fact-crosstab-editor.adoc](docs/help/fact-crosstab-editor.adoc).

### AdventureWorks sample (issue #180)

- New repo-root `adventureworks/` Hop project: restore Microsoft **AdventureWorks2025** into SQL Server 2025 Docker (`localhost:14333`), import a source model, generate a raw Data Vault, then a hand-authored Business Vault and Kimball slice loaded into Postgres `test_aw_edw` / `test_aw_ops` (not retail’s `test_edw`).
- Runner: `./scripts/run-adventureworks.sh up|load|update|spot-check`. Initial load writes a timings report, execution map, and project documentation including a bus matrix. `update` is a no-change incremental for timings. Tour: [docs/getting-started-adventureworks.adoc](docs/getting-started-adventureworks.adoc).

### Performance chart CME during pipeline run (issue #181)

- The results-pane Performance tab no longer throws `ConcurrentModificationException` (`Error in the Hop GUI : null`) when Hop's snapshot timer appends to live transform snapshot lists during a chart refresh. Snapshot lists are copied (without fail-fast iterators) under the same lock Hop uses before they are charted. A leftover race skips that tick instead of aborting live refresh.

### Kimball bus matrix (issue #177)

- **Business process catalog** metadata holds domains and process levels 1–3. Facts tag **Business / L1 / L2 / L3** on the General tab.
- Open a derived bus matrix from a resource definition group, EDW Journey (Dimensional **Bus matrix** node), the dimensional canvas toolbar, or **Tools → View bus matrix…** (group combo, filter, frozen headers sized to content, 45° trapezium dimension names, click-through, CSV/SVG export).
- `hop bus-matrix -g <group>` writes CSV or SVG. Project documentation includes a Bus matrices page per group, with links from dimensional model and fact pages.

### Record definition property tab gaps (issue #179)

- Hidden property groups (physical file, Iceberg, CSV format, and others) no longer leave blank space between visible sections such as **Physical table** and **Data Vault source**. The properties scroller sizes to the visible groups only.

### AI Help uses the Hop AI Assistant icon

- Toolbar, context-menu, and advisor combo icons use Hop's `ai-provider.svg` (speech-bubble neural net) instead of hopper-edw's `datavault-ai-help.svg`.

### Hop Web lineage view AI Help (issue #178)

- Clicking a lineage node no longer throws `NoSuchMethodException` for `openAiAdvisorNodeContext` when building the context dialog. Node actions (including AI Help) are registered on a plain `@GuiPlugin` with a no-arg constructor, the same pattern as **Show lineage**, instead of on the RAP graph widget. Action names/tooltips use `i18n::` keys on that plugin class so Hop Web resolves them (package-qualified `i18n:pkg:key` does not pass the plugin classloader).

### Apache Hop 2.20.0-SNAPSHOT

- **Generate DDL** / **Generate SQL** open Hop's floating Database SQL editor (`DatabaseWorkbenchDialog.openSql`) instead of the removed Simple SQL Editor (`org.apache.hop.ui.core.database.dialog.SqlEditor`).
- Compile and runtime pin is **Apache Hop 2.20.0-SNAPSHOT** (Java 21 unchanged). Language Model Chat is no longer bundled in the plugin zip.
- Data Vault, Business Vault, and dimensional **AI Help** open the Hop AI Assistant workbench (`IAiAdvisor` / `#8330`). Chat-only advisors also cover source models (`.hsm`), lineage views (`.hlv`), execution maps (`.hem`), and the **EDW Journey** perspective. Business Vault and dimensional Help can now apply structural proposals (add SCD2/PIT/business table/source query/BV bridge/dimension/fact/bridge/junk, bind DV or staging source, SQL, layout). Pipeline and workflow AI Help, and the hopper-edw AI Configuration tab, are removed (Hop owns those surfaces).
- Business Vault **bridge** tables (`BvBridge`): canvas add/edit, hub/link derivatives, layout and DDL of hub hash keys plus optional weight, load from a bound DV link or authoring SQL, Business Vault Update execution, and AI `ADD_BRIDGE` on `.hbv`.
- Hop Web explorer HTML for generated project documentation prefers the Hop explorer-file URL with a document base (`#8297`). Plugin Help still uses the hopper-edw RAP handler.
- `/hop/sourceModelData` declares `@HopServerServlet(requiredPermission = "run.execute")` instead of reflecting on a 2.19-only mapper.
- **Diagram export:** `.hsm` / `.hdv` / `.hbv` / `.hdm` / `.hem` register as Hop Diagram Exporter subjects (SVG, PDF, PlantUML, Draw.io, Mermaid). File → Export diagram and `hop export -f model.hdm --format puml` work. `.hlv` SVG still needs an open Lineage View tab (live session graph). `hop svg` and `hop architecture-export` remain as compatibility / multi-model commands.

### Gantt / presentation SVG and PDF export (issue #174)

- Saving a Gantt (or Performance) chart as PDF or SVG no longer writes `${PROJECT_HOME}` as a literal folder under Tomcat. Hop Web downloads the file in the browser. Desktop still uses the VFS save dialog, and the selected path is resolved before writing.

### Hop Web source-model JDBC explorer

- JDBC `DatabaseMetaData.supportsSchemasInTableDefinitions()` is true so Hop's Database perspective lists `crm` as a schema and `customer_address` as a table. Previously it flattened to `crm.customer_address` and quoted the whole identifier (`SELECT * FROM "crm.customer_address"`).
- Table column lists in the Database perspective used `SELECT * FROM t LIMIT 0`, which produces no pipeline rows and therefore no field metadata (views still returned rows). Layout SQL now uses `LIMIT 1`, prepared-statement metadata is disabled (hop-hsm `getMetaData()` is null), and empty previews still serialize column metadata.
- Apache Hop Source Model combo methods return `List<String>` so the connection dialog no longer ClassCasts on Authentication / OAuth grant.
- `/hop/sourceModelData` loads the Hop Web project metadata folder (`PROJECT_HOME` / `HOP_PROJECT_FOLDER`) so table/view listing works; ping never needed that and Test Connection could succeed with an empty explorer.
- Ignore Hop Server's default **empty** metadata provider (Hop Web). That was skipping the project folder, so explorer/query found no `source-model-service`.
- Load `HOP_ENVIRONMENT_CONFIG_FILE_NAME_PATHS` (DB_HOST / DB_PORT / …) so SQL preview can open PostgreSQL instead of `jdbc:postgresql://${DB_HOST}:${DB_PORT}/…`.

### Hopper presentation embed no longer drops EDW metadata

- `HEnvironment.initEmbed` unregisters every `org.hopper.*` metadata type (so presentation types stay out of the Metadata perspective). That also removed hopper-edw types such as **source-model-service**. Embed now snapshots `org.hopper.edw.*` metadata and puts it back. Source model service is also registered on `HopEnvironmentAfterInit` like the other EDW types.

### Source model JDBC authentication (Hop Web)

- Thin `jdbc:hop-hsm:` client supports **Basic**, **Bearer**, and **OAuth 2** (`client_credentials` / `refresh_token`). Tokens stay in JDBC properties, not the URL.
- Apache Hop Source Model connections expose Authentication and OAuth 2 fields in the RDBMS dialog.
- `/hop/sourceModelData` registers itself with Hop Web RBAC when the running Hop has a plugin permission overlay (`run.execute`).
- Retail example connection **hsm-crm-web**: `localhost:8080`, schema `crm`, Authentication Bearer (paste a Hop Web JDBC token; do not commit one).

### Hopper presentations in Hop GUI (issue #170)

- Pipeline execution results have a **Performance** tab: live multi-series transform throughput (and related metrics) over time, from Hop `PerformanceSnapShot` data. Local runs enable snapshot capture for that execution without dirtying the `.hpl` file. Rows/second matches the Metrics panel (max of inbound vs outbound rows per interval, so generators and pass-throughs are not stuck at 0). The chart keeps the series inside the axes, formats Y labels as integers (`###,###,##0`), omits crowded X labels, sorts elapsed seconds numerically, and puts transform names in a right-hand legend.
- The Performance and Gantt result tabs show a zoom toolbar (in/out/100%/width/height/page), SVG/PDF export, and a live refresh rate (Paused, 1s–30s).
- On Hop Web the Gantt tab fills the results pane: the RAP Browser is laid out to the pane (no nested iframe scrollbars from CSS `transform:scale`), the page height tracks the viewport under Fit width, and Gantt rows grow into extra height.
- Live Performance (and Gantt) refresh on Hop Web replaces SVG in the existing RAP Browser instead of `setText` every tick. RAP never fires `ProgressListener.completed` for `setText`, so each update was reloading the iframe, packing the wrap toolbar, and reflowing the whole GUI.
- Workflow execution results have a **Gantt** tab of action start/end times (including running actions and nested workflows), matching the Grid tab pairing.
- Both tabs use `HSimplePresentation` + `HPresentationViewer`. On Hop Web the SVG is hosted in a RAP `Browser` with a small JavaScript shell that replaces SVG in place on the 1s refresh (no iframe reload).
- Hop GUI can open Hopper presentations without a local web server. **Tools → Project presentation…** (and the matching main-toolbar button) **generates** a project dashboard from Hop execution information (duration trend, status comparison, recent runs) and shows it in `HPresentationViewer`. Explorer toolbar / context menu **View execution presentation** does the same for a selected `.hpl` / `.hwf`.
- Dashboards are built on the fly with `HSimplePresentation` into an isolated in-memory catalog (themes + in-memory row connectors). They are **not** stored under project `metadata/presentation/` and presentation-core types are **not** registered in the Metadata perspective.
- The SWT viewer lives in `hopper-presentation-swt` and shares `HPresentationSession` with REST (layout, hit-test, `OPEN_PRESENTATION`). It **fits the page to the canvas** on open and resize, with zoom in/out/100%, fit width/height/page, Ctrl+wheel zoom, scrollbars when zoomed in, and a **Page N of M** indicator. Chrome modes `FULL` / `MINIMAL` / `NONE` cover dashboards down to small charts.
- Component/connector plugins are still registered at Hop startup (Hop skips plugin `lib/` jars). Without that, generated presentations fail with missing `HLabelComponent`.

### Modeler table alignment

- Data Vault, Business Vault, and Dimensional table cards round their width up to the canvas grid. With snap-to-grid, both the left and right edges land on grid lines so tables can be aligned on either side. Width still snaps when the grid dots are hidden.

### EDW metadata category

- Plugin metadata types appear under **EDW** in the Metadata perspective (tree, overview, and New-type menu) instead of **Other**. Source model service stays under **Servers and Web Services**.

### Project documentation on Hop Web (issue #169)

- **Tools → Generate project documentation…** shows a cancelable progress dialog on Hop Web (server-push updates) instead of a frozen wait cursor.
- Generated HTML opens in the File explorer perspective through a RAP handler, so CSS, header/sidebar chrome, search, and in-page links work. Hop's generic HTML tab uses `Browser.setText()` and has no document base.
- Nested pages (for example `workflows/workflows/run-retail-initial.html`) emit the correct number of `../` segments for `assets/css/hop-doc.css` and `print.css`. A leading slash in a VFS relative path used to add an extra `../`, so stylesheets 404'd.
- Opening generated documentation on Hop Web uses the same RAP handler as plugin EDW docs (`servicehandler=hopperEdwDocs&file=…`) in the **regular browser**, not the explorer HTML tab. The File explorer context menu has **Open in browser** for HTML (and a documentation folder's `index.html`).

### Resource group load metrics

- **Update resource definition group** paints a live badge (clock / stall / fail) and an idle metrics glyph on the workflow canvas. Click the badge or **View load metrics** to open **This run** (every model in the wave, current table, live transform metrics) and **History** (recent OPS workflow load overviews).

### Fact table load duration in EDW Journey (issue #168)

- Last-model-load duration is elapsed wall-clock time (`load_run` finished − started), not the sum of overlapping transform durations. Fact pipelines with parallel dimension lookups no longer show ~13 minutes when the load itself took ~2 minutes.
- The journey overlay recomputes that duration from `load_run` timestamps so already-published overview rows display correctly without a new load.
- Per-table duration charts prefer `load_pipeline_metric.duration_ms` (pipeline wall-clock) over summed transform times.

### Load duration overview on Hop Web (issue #165)

- The modeler metrics panel is available on Hop Web. RAP cannot host the desktop duration-bar canvas, so the pane shows a table: one row per model table, one column per run, durations in the cells.

### EDW documentation on Hop Web (issue #166)

- The EDW documentation button resolves the plugin folder from the `hopper-edw-<version>.jar` entry on the plugin classpath (and from Tomcat `CATALINA_HOME` / `CATALINA_BASE` when present), instead of only a relative `plugins/misc/hopper-edw` path.
- On Hop Web the docs are served through a RAP handler so the browser can follow the HTML that lives on the Tomcat host.

### Fact load metrics with parallel copies (issue #164)

- Load-run and live metrics now sum every parallel copy of a transform, not only copy 0. Staging-file bulk loads with **Target table parallel copies** greater than 1 no longer under-count fact insert rows.

### Junk Dimension SQL (issue #163)

- The **SQL** button on the Junk Dimension transform no longer throws `NullPointerException` when the dialog builds a temporary meta without a parent pipeline. Connection lookup uses the pipeline passed into `getSqlStatements` / `analyseImpact`.

### Junk dimension hash-key index

- Updating the target database structure for a junk dimension now creates a lookup index on the hash-key column (`idx_<table>_hk`). Shared hash/surrogate keys (for example `d_orders_junk.orders_junk_hk` in `retail-f-orders.hdm`) are indexed when no primary key already covers that column.

### Junk dimension target table (issue #162)

- Inline junk dimension transforms on a fact load pipeline now target the junk dimension table (for example `d_orders_junk`), not the fact table.

### Hop Lineage View on Hop Web (issue #167)

- Opening a lineage view no longer crashes Hop Web with `NoSuchMethodError: FontData.<init>(FontData)`. RAP has no copy constructor; bold/fixed fonts use `FontData(name, height, style)` like Hop core, and Hop Web skips unused bold-font derivation.
- The details pane no longer calls `Text.setTopIndex` (absent on RAP). Hop Web scrolls with `setSelection(0)` and the vertical scroll bar; desktop `StyledText` still uses `setTopIndex`.

### Hop Lineage View on Hop Web (issue #161)

- Opening a lineage view no longer crashes Hop Web with `NoClassDefFoundError: StyledText`. RAP does not ship that widget; the details pane now uses a plain text control in the browser (desktop keeps styled markdown). **View as HTML** still opens the formatted details.

### BV SCD2 generated loaders (issue #157)

- Generated Table Output and native bulk-loader field lists include every SCD2 mapping with **Load** enabled. Missing satellite attribute metadata falls back to String so mapped columns are not dropped.
- Hash-key type and length come from the parent hub / Data Vault configuration (`BINARY` + MD5 → `BINARY(16)` on SingleStore, not unbounded `VARBINARY`).
- A Linked Hub / **Parent hub** is enough to resolve grain even when a satellite has no parent of its own.
- Suggest mappings and Check model enforce target identifier length (PostgreSQL 63, MySQL/SingleStore 64).

### Execution maps (issue #159)

- Crawling a workflow no longer tries to load the **Generate execution map** action's own `.hem` output. That file is written after the crawl, so the previous load logged VFS `is not a file` (including on Windows 11).
- `.hem` load/save uses Hop VFS native filenames (Windows drive letter) and creates the output folder when missing.

### Project documentation

- On Windows, pipelines, workflows, models, and project folders are documented again (issue #158). Generation used VFS `FileName.getPath()`, which omits the drive letter, so Hop could not reopen those files and only metadata pages were written.

## [0.10.0] — 2026-09-06

Requires **Apache Hop 2.19.0** and **Java 21**.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v0.10.0/hopper-edw-0.10.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/hopper/hopper-edw/0.10.0/hopper-edw-0.10.0.zip) (`org.hopper:hopper-edw:0.10.0`)

### Project documentation (issue #25)

- Generate a self-contained HTML+JS documentation set for a Hop project (`hop project-doc`, **Generate project documentation** action, **Tools → Generate project documentation…**)
- Documents pipelines, workflows, `.hsm`/`.hdv`/`.hbv`/`.hdm`/`.hem`, tables with source-to-target lineage, metadata (secrets redacted), and catalog records
- Zoomable SVG (light and dark), header search over an embedded index (`file://` safe), system/light/dark theme
- Sample CSS themes (`default`, `compact`, `high-contrast`) plus a generated `theming.html` contract
- Missing transform/action icons (for example `sortedmerge.svg` not found on the plugin classloader) draw a placeholder instead of failing the pipeline or workflow page
- Metadata property tables use `@GuiWidgetElement` labels and tooltips (including `i18n::` keys) when present
- Tools → Generate project documentation shows a cancelable progress dialog
- Sidebar navigation is a collapsed tree (type → project folder, parent model, or metadata virtual path), sorted case-insensitive; every page includes the full tree, expand state is remembered, and the header shows a breadcrumb with search and a theme combo on the right
- Markdown notes rewrite links to pipelines, workflows, models, and tables onto the generated HTML pages (resolved from the source file’s folder)

### BV SCD2 parent hub on the canvas

- Drag a **Linked Hub** onto an SCD2 table (or set **Parent hub** in the dialog) to show grain identity and where the business key(s) live. One hub per SCD2 table; satellite derivatives stay the history feeds
- The canvas draws that hub link, the SCD2 card lists `HUB: …`, and ELK layout treats it as an edge. Sample `.hbv` models (vault1, Customer 360, retail-360, SCD2 calculations) include the hub alias

### SQL Expression transform throughput

- Per-row evaluation no longer clones the input layout or looks up output fields by name (precomputed write indexes + cached value metas). Wide SCD2 rows with a few calculations avoid O(n) name scans
- New calculated fields are written into Hop's over-allocated row (`RowDataUtil.resizeArray`); the Object[] is copied only when there are not enough spare slots
- `MD5()` reuses a thread-local digest; `DATE_FORMAT()` compiles the format string once and writes into a shared buffer
- SCD2 table dialog **SQL Expression copies** (below hash-key partitions) is a variable-aware field (for example `'${SQL_EXPRESSION_COPIES}'`) written onto the generated transform so DTAP environments can set their own copy count; rows are round-robin distributed when copies is not 1

### BV source query SQL highlighting

- Source query dialog SQL editor uses Hop's StyledText SQL highlighter (keywords, comments, strings, connection reserved words)
- Source query dialog OK warns and refuses to save when another Business Vault table already uses that name
- Authored source-query SQL strips `--` line comments and `/* */` block comments before Get fields, Preview, and generated Table Input (so a trailing `--` cannot comment out the wrapping subquery)

### BV SCD2 Suggest mappings source picker

- **Suggest mappings** on the SCD2 Field mappings tab asks which linked satellites and source queries to fill, so you can map a subset without adding every source at once

### Coach source filter, catalog preview limit, quieter catalog connect (issues #154–#156)

- Coach panel and **Add coaching sources** have a filter box so a long source list is searchable
- Catalog record-definition **Preview rows** caps at 1000 and adds a dialect `LIMIT`/`TOP` clause to the preview SQL
- File data catalog connect message is **Detailed** instead of Basic, so it no longer repeats on every catalog touch at normal log level

### BV SCD2 field mappings: fresh Data Vault attributes, honest Suggest/Validate

- **Suggest mappings** reloads the linked `.hdv` instead of using the BV canvas snapshot, so satellite attributes appear without closing the DV/BV tabs
- Saving a `.hdv` refreshes open Business Vault tabs that reference it
- Suggest and Validate explain missing Data Vault models, unresolved satellites, and empty attribute lists instead of staying silent
- Field mappings row checkbox (Load) removed; dialog-authored mappings always load to the BV table (`calculationOnly` in existing `.hbv` files is unchanged)
- Check model errors when an SCD2 table has satellite derivatives but no Data Vault model is loaded

### Execution metrics Generate SQL and OpenLineage OPS schema

- **Generate SQL** on the Execution metrics profile opens dialect-specific `CREATE` statements for `load_run` / `load_pipeline_metric` / related OPS tables
- OpenLineage ops enrichment inherits the profile schema when the export action leaves **Ops schema** blank (retail tables are `dv_ops.load_pipeline_metric`, not the connection default)
- Missing-table warnings name the connection and schema and point at Generate SQL instead of looking like an empty result

### BV SCD2 hub business keys and calculation-only mappings (issue #153)

- SCD2 **Include hub business keys** left-outer Merge Joins parent-hub BK columns after collapse, immediately before SQL calculations (identity only; not version drivers). The SCD2 merge/repeat/incremental chain is unchanged
- **Load hub business keys** (enabled with Include hub business keys) writes those columns to the BV table; uncheck to keep them on the stream for calculations only
- Include hash key, Include hub business keys, and Load hub business keys are checkboxes
- Lineage tab lists every loaded column, including hub business keys and the parent hash key
- Check model errors: Load=No with Incremental; hub BKs without Include hash key, on link-parent satellites, or with name collisions

### Multi-satellite SCD2 sorts hash keys the way Hop merges them

- Generated SCD2 `TableInput` `ORDER BY` for STRING/HEX hash keys uses a Java `String.compareTo` collation (Postgres `COLLATE "C"`, SQL Server `Latin1_General_100_BIN2`, MySQL/SingleStore `BINARY`)
- Locale collations such as Postgres `en_US.utf8` sort `10-` before `1-`; Hop's `SortedSchemaMerge` does the opposite, so Repeat Fields missed some keys and Customer 360 current-state row counts drifted under hash-key partitions (396 vs 453)
- `customer-360-bv-current-golden` is the carried-forward current 360 (one open row per hash key)

### Integration-test metrics overview shows suite failures

- Each Hop run writes `metrics/<engine>/_hop-run.json`; collect-metrics includes it as `modelName=_hop-run` with `success=false` when the orchestrator exits non-zero
- Overview CSV also has an `errors` column (load-pipeline Hop errors). The printed table lists the suite row first and a **FAILURE ROW(S)** block so golden / Check model failures are visible

### Harvest applies data type mappings on rediscovery

- PIPELINE, JSON, and COMPOSITE schema harvest / validation reload attached **Data type mapping** profiles (same path as catalog publish)
- String fields without length that map to length 2000 (`premodel-defaults`) no longer fail the schema gate as `FIELD_TYPE_CHANGED` against the catalog contract (retail `asn-package-lines`)

### Stale catalog vs source model is explicit

- Source model **Check model** and card **Validate** compare the published catalog feed to the current effective layout and error when the catalog still has the last publish
- Schema-gate `FIELD_TYPE_CHANGED` on PIPELINE / JSON / COMPOSITE says to **publish the source model card**, and offers republish instead of widening hub/link keys from the stale catalog length
- Saving a `.hsm` asks to publish stale catalog feeds (MessageDialogWithToggle **Don't remind me after save**). Option: **Configuration → Data Vault 2.0 → Remind to publish catalog feeds when saving a source model** (default on)

### BV SCD2 calculations (issue #150)

- SCD2 tables can attach deterministic SQL scalars (`CASE`, `COALESCE`, `CAST`, …) that run **after** Group By collapse and do not drive new versions
- New **SQL Expression** transform (Calcite, database-independent) is reused by generated SCD2 pipelines
- Dialect CAST forms `expr :> TYPE` and `expr::TYPE` are rewritten to standard `CAST`
- SQL Expression can optionally link a Business Vault model file and SCD2 table; runtime then loads calculations from that table
- **Generate calculation unit test** on an SCD2 table creates a Hop pipeline unit test (input/golden data sets + slim Dummy → SQL Expression → Dummy pipeline). Optional capture samples 100 collapsed warehouse rows; production loads are not sampled
- Integration fixture `tests/scd2-calculations/`: deleted-flag `CASE` + `CAST('Default value' AS VARCHAR(720))` on a single-satellite SCD2 table, golden current-state after initial and update loads
- Check model column tests convert Timestamp/Date inputs from text instead of treating the string as a native value
- Calculated columns are extra target fields; mapped attributes stay stored so incremental rebuilds can recompute expressions
- SQL expression editor (shared with the SQL Expression transform): result name, type, length, precision, description, field/pattern insertion, large SQL widget
- Residual source-model Free SQL / `jdbc:hop-hsm:` Project with `CASE`, real `CAST`, and N-arg `COALESCE` emits **SQL Expression** (Calculator still handles `+ - * /` and 2-arg NVL)
- SQL Expression MySQL / SingleStore scalars for migration: n-arg `CONCAT` (null in, null out), `HEX`, `UNHEX`, `MD5`, `DATE_FORMAT`, SingleStore `TO_DATE`

### SCD2 table dialog OK is not blocked by configuration errors (issue #137)

- Closing the Business Vault SCD2 table dialog with **OK** still shows validation errors, then offers **Save the table anyway?**
- Model and satellite configuration issues (missing target database, open-end sentinel, and similar) no longer force **Cancel** and lost edits
- **Validate** and **Check model** still report the same errors; Business Vault Update still fails until they are fixed

### Relationship lines prefer side attachments (issue #135)

- Table-to-table relationship lines stay on left/right edges until about 50° of inclination (was ~25–30° for typical wide cards)

### Import tables shows progress (issue #134)

- Catalog **Import database tables**, source-model **Import schema**, and dimensional **Import database tables** run JDBC listing and per-table import under Hop's cancelable progress dialog (wait cursor on Hop Web)
- Cancel stops before the next table; already-written catalog records and imported canvas tables are kept
- CSV / Parquet / Iceberg catalog import shows a wait cursor while discovering the file or table schema

### Partition large BV SCD2 loads (issue #141)

- SCD2 table option **Hash-key partitions** (None / 4 / 8 / 16) splits a Full rebuild so each satellite `ORDER BY` covers a first-byte slice of the parent hash key
- A generated workflow truncates the BV target once, then a driver pipeline runs the parameterized SCD2 pipeline for partition numbers `0 .. N-1` (`'${PARTITION_COUNT}'`, `'${PARTITION_NUMBER}'`)
- Truncate is always a SQL action; Table Output and Native bulk then append each partition
- Staging file writes `{pipeline}-${PARTITION_NUMBER}-${copy}.csv` per partition, then bulk-loads those files from the wrapper workflow
- Incremental build mode cannot be combined with hash-key partitions
- Business Vault Update runs partitioned SCD2 wrapper workflows before the free-pipeline orchestrator

### Read-only existing Data Vault models

- Data Vault configuration checkbox **Read-only existing vault** documents an already-built raw vault so Business Vault and dimensional models can sit on top
- Data Vault Update, Generate DDL, and Debug are refused; Update resource definition group skips that `.hdv` and continues BV/DM
- Model check keeps referential integrity only (hash keys, parent hubs/links, names, attributes) and does not require record sources or load settings
- Use a dedicated configuration object; per-table **External read-only** remains the mixed-ownership mode

### BV SCD2 does not read omitted satellite record-source columns (issue #138)

- Generated SCD2 satellite `TableInput` SQL omits the vault record-source / source-indicator column when **Store record source indicator** is off on that satellite
- Multi-satellite SCD2 pipelines never select that physical column (BV record source comes from `_bv_source` / satellite config)
- When the column is omitted, a Constant still fills the BV SCD2 record-source field from the satellite config or satellite name

### Dialog Help opens plugin HTML (issue #133)

- Help buttons open the plugin-shipped AsciiDoc HTML (`plugins/misc/hopper-edw/docs/`), not classpath markdown stubs or hop.apache.org 404s
- Help opens the HTML file in the system browser (file URL) so in-page links such as `../business-vault-sql-view.html` resolve; Hop's explorer HTML tab uses `Browser.setText()` and has no document base
- New `docs/help/` dialog pages plus type-specific topics (source table/query/JSON/pipeline, BV SQL table, dimensional table types)
- Harvest action name field is filled and saved; Source Pipeline dialog has a Help button
- Metadata editors and remaining plugin transforms/actions use the same Help path

### Maven coordinates and install path

- Maven: `org.hopper:hopper-edw` (was `org.apache.hop:hop-datavault`; the rebrand briefly used `org.projectdatahopper.hop`)
- Plugin zip unpacks to `plugins/misc/hopper-edw/` (was `plugins/misc/datavault/`). Remove the old folder before installing this build
- Thin JDBC module groupId is `org.hopper` as well (`hop-hsm-jdbc`)

### Java packages `org.hopper.edw`

- Plugin code lives under `org.hopper.edw.datavault`, `org.hopper.edw.catalog`, `org.hopper.edw.quality`, `org.hopper.edw.databases.hopsourcemodel`, and `org.hopper.edw.hsm.jdbc` (was `org.apache.hop.*` for those trees)
- Apache Hop API packages (`org.apache.hop.core`, `org.apache.hop.ui`, …) are unchanged
- JDBC SPI and the thin client `Automatic-Module-Name` follow the new names; `jdbc:hop-hsm:` is unchanged

### Product identity: Data Hopper EDW

- Repository home: [ProjectDataHopper/hopper-edw](https://github.com/ProjectDataHopper/hopper-edw) (transferred from `mattcasters/hop-data-vault`; old GitHub URLs redirect)
- Product name: **Data Hopper EDW** — Apache Hop plugins to build an Enterprise Data Warehouse, not a Data Vault-only tool
- Maven coordinates: `org.hopper:hopper-edw`. Marketplace: `./hop marketplace install hopper-edw`
- Assembly zip: `target/hopper-edw-*.zip`. Unzip layout: `plugins/misc/hopper-edw/`
- License remains Apache License 2.0; copyright **i-Bridge bv**. Not an Apache Software Foundation release
- **0.9.0 cutover:** uninstall `$HOP_HOME/plugins/misc/datavault` from the old `hop-datavault` artifact, re-import [`hop-marketplace-repo.yaml`](hop-marketplace-repo.yaml), then install `hopper-edw`. Release 0.9.0 remains at `org.apache.hop:hop-datavault` on Nexus

### Jinja macros and dbt-core import (issue #72)

- Business Vault SQL tables render `{% set %}` / `{% if %}` / `{% for %}` and project macros via sandboxed Jinjava (whitespace matches dbt-core: `trim_blocks` / `lstrip_blocks` off)
- Plugin zip unpacks Jinjava runtime jars into Hop `lib/core` (`jinjava`, `immutables-exceptions`, `algebra`, `big-math`, `java-ipv6`, `jackson-dataformat-yaml`) so Hop GUI's application classloader can load `ExtendedSyntaxBuilder` and `FromYamlFilter`
- Jinja render also sets the plugin thread context classloader as a fallback when only the plugin folder is copied
- New **Jinja macro library** metadata (editor + test-render); `var()` prefers Hop variables
- **Import dbt models** on the BV canvas (scan `dbt_project.yml` + SQL + YAML + macros)
- Workflow action **Import dbt project** for CI re-import
- One-arg `ref()` also resolves sibling `.hbv` files; optional table schema and column notes
- Integration fixture: `sat_customer_hb_jinja` in `vault1.hbv`
- Guide: [docs/dbt-import.adoc](docs/dbt-import.adoc)

### Target type mappings (issue #127)

- New project metadata **Target type mapping**: ordered Hop-type + length/precision rules emit native SQL types (`CHAR(1)`, `NVARCHAR({length})`, `timestamp(6) with time zone`) **before** Hop dialect DDL
- Select the mapping on **Record Definition DDL**, **Update resource definition group**, and single-model DV / BV / DM Update; unique auto-match when exactly one mapping names the target connection
- `{length}` / `{precision}` placeholders and Hop `'${variables}'`; SQL Server UTF-8 rewrite is skipped for rule-matched columns
- Retail sample: `vault-target-mapping` (String length 1 → `CHAR({length})`) selected on `run-retail-update-models.hwf`
- Editor screenshots: Rules and Preview tabs
- Guide: [docs/target-type-mappings.adoc](docs/target-type-mappings.adoc)

### Jenkins / Maven docs rewrite

- Generated-docs `.adoc` href rewrite runs in Java (`RewriteAdocHrefs`) so `mvn verify` no longer requires `python3` on CI agents

## [0.9.0] — 2026-08-16

Requires **Apache Hop 2.19.0** and **Java 21**.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v0.9.0/hop-datavault-0.9.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/apache/hop/hop-datavault/0.9.0/hop-datavault-0.9.0.zip) (`org.apache.hop:hop-datavault:0.9.0`)

### SQL Server live source schema

- JDBC catalog lookup now resolves `${DB_NAME}` (and similar) before `DatabaseMetaData.getColumns`. SQL Server treats catalog as a real database name and failed model check with `Database '${DB_NAME}' does not exist`.

### CSV satellite hash keys

- `DvHashKey` now hashes the compatible (unformatted) integer/number string, so file sources that apply catalog `Integer` length no longer produce padded keys such as ` 000001001` while the hub hashes `1001`
- Satellite catalog mappings include parent-key hash inputs, not only attributes

### EDW logo and in-GUI documentation

- Navy/cyan **EDW** wordmark (`edw-logo.svg`) in Hop’s logo palette
- Main toolbar button and **Help → EDW documentation** open the plugin-shipped `docs/index.html`

- Converted [docs/feature-overview.adoc](docs/feature-overview.adoc) so the plugin HTML set includes `feature-overview.html`

### Offline HTML docs and architecture SVGs

- Architecture pictures are committed SVGs under `docs/images/diagrams/`, generated from PlantUML (`docs/diagrams/`, Smetana layout)
- User-facing `.adoc` files no longer use Markdown fences or live Mermaid listings
- `mvn package` writes `target/generated-docs/` and includes `plugins/misc/datavault/docs/` in the plugin zip

### First-time EDW architecture and getting-started guide

- [docs/architecture.adoc](docs/architecture.adoc) — catalog as contract bus, resource definition group spine, build vs run, four controls
- [docs/getting-started-edw.adoc](docs/getting-started-edw.adoc) — build-from-scratch order: Configure EDW → `.hsm` → catalog → `.hdv` → resource definition group → Update RDG → same group for BV/DM
- [docs/resource-definition-group.adoc](docs/resource-definition-group.adoc) — first-class RDG page (was only implied by validation / update docs)
- Retail tutorial reframed as a **tour** of the finished sample; README Usage and plugin “Typical workflow” follow the golden path

### Shared model configuration metadata (issue #126)

- Four project metadata types: Source Model, Data Vault, Business Vault, and Dimensional configuration
- Models reference a named configuration (`configurationName`); older embedded `<configuration>` blocks still load
- Edit model dialogs pick a shared configuration or extract an embedded copy; settings live in the Metadata perspective
- New-project dialog offers a local catalog plus the four standard configuration elements
- **Tools → Configure EDW setup...** reopens that dialog after it was dismissed
- retail-example and integration-tests now use shared configuration objects instead of duplicating settings in every model file
- Guide: [docs/datavault-configuration.adoc](docs/datavault-configuration.adoc)

### Optional Data Vault orphan handling (issue #77)

- Model **Orphan handling** policy (`PASS` default, plus `INFER` / `SENTINEL` / `QUARANTINE` / `FAIL`) with link/satellite overrides and hub **Allow inferred inserts**
- **Also load parent hubs...** on link/satellite dialogs and optional source-to-vault seed so child feeds can populate parent hubs
- Generated load fragments for non-`PASS` policies; Data Vault Update creates the quarantine table when needed
- Model check does **not** treat a child/link source that is absent from the parent hub as an error (`PASS` is the usual hub-from-parent / link-from-child pattern)
- Guide: [docs/datavault-configuration.adoc](docs/datavault-configuration.adoc), plan [docs/plans/orphan-prevention-plan.md](docs/plans/orphan-prevention-plan.md)

### Generate Data Vault from a source model (issue #125)

- Source modeler **Generate Data Vault…** and vault modeler **Generate from source model…** classify selected `.hsm` tables (PKs + relationships) and add hubs, satellites, and links after a review screen
- Same-PK clusters become one hub; junction/transaction tables become links (optional dependent child keys and link satellites); leftover FKs become binary links
- Existing vault hubs are reused when business keys or catalog feeds already match; catalog publish is optional
- Queries, JSON extractions, and pipeline cards classify with the same grain rules; multi-FK feeds can emit one n-ary transactional link
- Lookup / code tables can become **reference tables**; self-FKs become a hub alias plus a hierarchy link
- Coach panel **Generate DV** and unmapped-source insight; AI Help includes sibling `.hsm` classification JSON
- Guide: [docs/generating-data-vault-from-source-model.adoc](docs/generating-data-vault-from-source-model.adoc)

### Hop Web lineage view (issue #79, plan PR 12)

- `.hlv` uses the same experimental Hop Web SVG canvas stack as `.hsm` / `.hdv` / `.hbv` / `.hdm` / `.hem` (not part of #119)
- Details sash and Markdown pane are constructed under RAP; settings dialog fields scroll so the wizard fits a browser viewport
- Empty / loading / error text is painted in the SVG snapshot, not only the status label
- Card context waits for an unmoved mouse-up and snapshots click coordinates so RAP does not reuse a request-scoped `Event` after facet follow-up
- Lineage cards are not user-draggable; Marquez / folder / OPS URLs resolve in the Hop Web server JVM

### Hop Lineage View show pipeline

- **Show update/build pipeline** uses the opened model graph (not the active tab) and starts generation after the context menu finishes, so the validation progress dialog is not cancelled by the tab switch
- Dimension aliases (for example `dm/retail-f-inventory/d_product`) follow the referenced dimension and open that update pipeline instead of staying on the consuming fact model

### Hop Lineage View details pane

- Right-hand node details are Markdown, rendered with the same viewer as dialog Help, plus **View as HTML**

### Hop Lineage View name hover

- Node names underline on mouse-over; clicking the name updates the details pane only. The context dialog opens from a click on the rest of the card, same as the other modelers

### Hop Lineage View card labels

- Long job/dataset names use the card width instead of a 22-character cap, and overflow keeps the tail (`…/retail-f-order-lines/d_product`)

### Hop Lineage View connectors

- Lineage edges clip to card borders and show a small filled square at each attachment so lines that pass under other cards stay readable

### Hop Lineage View docs and retail sample (issue #79, PR 8)

- User guide: [docs/hop-lineage-view.adoc](docs/hop-lineage-view.adoc) — export is not a load, `${MARQUEZ_BASE_URL}` vs `${MARQUEZ_API}`, backends, Show lineage, OPS overlay
- Retail sample view `retail-example/models/f_orders-upstream.hlv`; optional `./scripts/smoke-lineage-view.sh` (not in `mvn test` or the DB matrix)
- Environment variable `${MARQUEZ_BASE_URL}` (`http://localhost:5001`) alongside existing `${MARQUEZ_API}`

### Hop Lineage View file type (issue #79, PR 4)

- Authorable `.hlv` view definition (File → New wizard, Explorer tab, save, search)
- Canvas refresh queries the selected lineage backend in the background and lays out an upstream table graph
- Toolbar zoom, SVG export of the session graph, and a read-only details pane for the selected node
- Tab name follows the `.hlv` filename; Marquez seeds fall back to search when the stored namespace does not match export (`retail-job` / `retail-dataset`)

### Hop Lineage View navigation (issue #79, PR 5)

- Click a lineage node to open the Hop model/table, catalog record, or generated update/build pipeline when `hop_export` / `hop_location` are present
- Marquez nodes fetch missing facets in the background on select before the context menu is shown

### Hop Lineage View OPS overlay (issue #79, PR 6)

- Optional last-load badges on lineage cards from the Hop OPS database (`dv` / `bv` / `dm`), with a stale export-time `hop_ops` fallback
- Never treats Marquez `latestRun.durationMs` as load telemetry

### Hop Lineage View from model tables (issue #79, PR 7)

- **Show lineage** on DV / BV / DM table context menus opens an unsaved upstream `.hlv` tab for that table
- Uses the single enabled lineage backend, or asks when several are enabled; passes the open model as `extraSnapshots` for Local-models

### Hop Lineage View query SPI (issue #79, PR 2–3)

- Headless `ILineageQueryService` with graph DTOs and `LineageGraphOps` (direction clip, depth, hide-jobs, layer filter)
- Adapters: Marquez 0.50, export-folder JSON, and local model collectors (`extraSnapshots` override)
- `@HopMetadata` **Lineage backend** (`lineage-backend`) with Marquez / folder / local-models editor and Test connection
- `latestRun.durationMs` is never treated as load telemetry

### OpenLineage hop identity facets (issue #79, PR 1)

- `hop_export` now includes `projectKey`, `resourceGroup`, `catalogConnection`, `physicalTableName`, and `targetDatabase` so a future Hop Lineage View can deep-link to models and catalog records
- `hop_location` now includes `catalogKey` and `catalogConnection` on source datasets
- Export stamps `resourceGroup` and a fallback `catalogConnection` onto each lineage snapshot before mapping
- Design: [docs/plans/hop-lineage-view-plan.md](docs/plans/hop-lineage-view-plan.md)

### Catalog data type mappings on hub/link loads

- `apply data type mappings` no longer rewrites catalog columns that the generated source stream does not read (for example source `load_date` on a hub that only selects business keys)
- Source-indicator mappings use the vault alias (`record_source AS x_record_source`) so Select Values does not look up a physical name that left the stream
- Link loads map only hub keys / dependent child keys / the record-source alias — not satellite attributes on the same catalog feed (`stock_qty`, `quantity`, `order_status`)
- If the generated stream layout cannot be determined, mappings are skipped instead of applying the full catalog
- Select Values metadata is emitted only when a field actually needs length, precision, conversion, or rename — a hop type alone is not enough

### Date generator load timestamp

- Date Dimension Generator token `@now` / `@load_ts` emits the transform init timestamp (same value on every calendar row); empty mask on a `Timestamp` field is treated as `@now`
- **Add load timestamp** on the transform dialog and dimensional Source tab appends that field (`load_dt`, or the model's load timestamp column)
- Type 1 date-dimension loads auto-inject the model load timestamp when the generator field table does not already include it, so generated calendars satisfy the required source `x_load_ts` / `load_dt` mapping

### Hop Web table context dialog (#123)

- Left-click on a table or card in the Source / Data Vault / Business Vault / Dimensional modelers again opens the context dialog under **Hop Web**. Icon-drag was armed on mouse-down (RAP has no move-while-held), so mouse-up treated every click as a completed drag.

### Data type mappings (#113)

- New project metadata type **Data type mapping** (`data-type-mapping`): ordered rules with match criteria (Hop type, source SQL type pattern, field name pattern, length absent) and target type/length/conversion options
- Resolver with attribute-level multi-profile merge; per-source field overrides win last
- Design-time validation for dangerous conversions (e.g. String→Date/Timestamp without conversion mask), rename collisions, unknown overrides, PK type changes, length narrowing
- `Select Values` builder (`DataTypeMappingPipelineSupport`) for load-pipeline injection
- HSM entities (`SourceTable`, `SourceQuery`, `SourceJson`, `SourcePipeline`) store profile refs + field overrides
- Source table dialog **Data type mapping** tab: attach profiles, field overrides, effective-fields preview
- **Catalog publish** writes effective fields + conversion block + optional `sourceStreamName` (rename)
- **DV load pipelines** inject `apply data type mappings` Select Values from catalog layout after source read (hub/link/sat/reference)
- File source coerce also applies length when present; full conversion via catalog injection
- **Data type mapping** tab on source **query / JSON / pipeline** dialogs (shared with table)
- Profile field actions: **Add** / **Select** / **Edit** Data type mapping metadata from the tab
- Source model **default data type mappings** (Edit model) applied on schema import and new cards
- Docs: [data-type-mappings.adoc](docs/data-type-mappings.adoc); retail example profile `premodel-defaults`
- Plan: [docs/plans/data-type-mappings-plan.md](docs/plans/data-type-mappings-plan.md)

### Hop Web modelers (#119)

- Render `.hsm` / `.hdv` / `.hbv` / `.hdm` / `.hem` graphs under **Hop Web** via the Hop SVG canvas stack (`CanvasSvgFacade.publishSnapshot`, requires Hop with [apache/hop#7873](https://github.com/apache/hop/issues/7873) / [#7874](https://github.com/apache/hop/pull/7874) and related web client fixes)
- Shared web shell (`HopGuiModelGraphBase`): register canvas, zoom handler, hover, drag arming on mouse-down, final position apply on mouse-up, `nodes`/`notes` maps for client previews
- Client polish (with Hop `canvas-svg.js` / `canvas-zoom.js`): card- and note-sized drag ghosts, note resize handles/outline, pan wireframe that undims on release, wheel zoom through the SVG overlay, active-tab SVG rebind (link follow / tab switch)
- Source model minimap content; BV/DV reference link navigation rebinds the shared SVG client to the target graph
- Execution map breadcrumb / drill zoom-fit uses the **focused** subgraph size (not full-document maximum)
- Skip load-duration chart pane under RAP (unsupported `ScrolledComposite.addPaintListener`); coach canvas DnD desktop-only
- Source model SVG export (`.hsm`) via `SvgExportService` / `SourceModelSvgPainter`
- Docs: [hop-web-modelers.md](docs/hop-web-modelers.md)

### Hop database type: Apache Hop Source Model

- Register **`@DatabaseMetaPlugin`** type **Apache Hop Source Model** (`HOPSOURCEMODEL`) so Hop connection metadata can use the thin hop-hsm JDBC driver against Hop Server source model services
- Ship `hop-hsm-jdbc` in the plugin zip (`plugins/misc/datavault/lib/`) so Table Input / Explore DB can load `org.hopper.edw.hsm.jdbc.HopHsmJdbcDriver` without a separate install

## [0.8.0] — 2026-08-10

Requires **Apache Hop 2.19.0** and **Java 21**.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v0.8.0/hop-datavault-0.8.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/apache/hop/hop-datavault/0.8.0/hop-datavault-0.8.0.zip) (`org.apache.hop:hop-datavault:0.8.0`)

### Free SQL over source models + Hop Server JDBC (#117 / #115)

- **Apache Calcite** free SQL against `.hsm` logical names: full database pushdown when safe; residual Sort / Merge Join / Filter / Group By / Calculator / MetaInject / JSON subgraphs when mixed
- **Free SQL** generation mode on source queries: Validate, Explain plan, Preview, Insert tables…, View generated pipeline
- Named source queries, Source JSON, and Source Pipeline feeds as SQL tables; schema-qualified names (e.g. `crm.order_header`) for DBeaver
- **Source model SQL** pipeline transform (runtime free SQL against a `.hsm`)
- **Source model service** metadata: public name → server-side `.hsm` path (no client filesystem exposure)
- Hop Server servlet **`/hop/sourceModelData`** and thin zero-dependency client module **`hop-hsm-jdbc`** for DBeaver (`jdbc:hop-hsm://{username}:{password}@{host}:{port}/{database}`)
- Docs and screenshots: [source-modeler-overview.adoc](docs/source-modeler-overview.adoc), [hop-hsm-jdbc/README.md](hop-hsm-jdbc/README.md), [plans/source-model-sql-virtualization-plan.md](docs/plans/source-model-sql-virtualization-plan.md)

### Source modeler: pipeline sources + Record Definition Input (data) (#116)

- Rename catalog **metadata** transforms: **Get Record Definition Names** / **Catalog Record Definition Metadata Output** (plugin ids unchanged)
- New **Record Definition Input** (`RecordDefinitionDataInput`): read actual data rows from a catalog record definition (same path as catalog Preview data)
- **Source pipeline** cards on `.hsm`: pipeline file, output transform, declared fields, import catalog lineage refs from Record Definition Input transforms (0..n), open pipeline, canvas drag/select/hover-edit like other cards, relationships, push-to-catalog as `PIPELINE`
- Catalog / DV load: `DvSourceType.PIPELINE` + MetaInject hub/link/sat builders using declared field contracts
- **Origin / Go to origin**: pipeline (and JSON/composite) publish stores `.hsm` provenance; catalog navigation opens the source model and selects the card (`SOURCE_MODEL`)
- **Schema harvest / gate**: rediscover pipeline feeds from the source-model field projection (or live transform) instead of failing as unavailable
- **Relationship lifecycle**: drop edges on endpoint rename; prune dangling relationships on `.hsm` load
- **Link dialog**: **Suggest mappings…** matches a selected catalog feed’s fields to participating hub business keys (empty maps only)
- Preview pipeline sources activates pipeline parameter defaults (e.g. `RETAIL_CSV_WAVE`) like design-time preview
- **Retail**: ASN XML waves + `pipelines/parse-asn-xml.hpl` + pipeline source **asn-package-lines** → `hub_package_line` / `sat_package_line` / `lnk_package_line` on `retail-360.hdv`
- Docs: [record-definition-data-input.adoc](docs/record-definition-data-input.adoc), [source-modeler-overview.adoc](docs/source-modeler-overview.adoc), [dv-link.adoc](docs/dv-link.adoc), [datavault-source.adoc](docs/datavault-source.adoc), [getting-started-retail.adoc](docs/getting-started-retail.adoc), screenshots `docs/images/source-modeler-pipeline-source-*.png`

### Source modeler: JSON feeds, validation, and retail shipment path (#114)

- **Source JSON** on `.hsm`: flatten a parent table/query JSON column into a catalog **`JSON`** `DV_SOURCE`; sample/propose fields, preview, publish; relationship endpoints include tables, queries, and JSON sources
- **Validate** source tables / queries / JSON extractions / relationships from dialogs (live schema compare, length noise reduced for non-string types)
- **JSON hub/sat/link loads**: inject static record-source indicator (or rename source-indicator field); hub sources **sort + distinct** identity fields so MergeRowsPlus CDC works on incremental loads (same as CSV/DB)
- **Link hash key**: `resolveLinkHashKeyFieldName()` defaults blank names to `name_LK`; validation ERROR only when unresolvable; generation never uses a raw empty field
- **Catalog field layout**: structured `dvSource.fields` / `physicalTable.fields` is authoritative (no dual-write of layout as `rowMetaXml`); type import prefers source data type / effective Hop type
- **Retail**: Kafka-style `order_shipment_event` + Source JSON `order_shipment_tracking` → `feed_order_shipment_tracking` wired into `retail-360.hdv` (`hub_order_shipment`, `lnk_order_shipment`, `sat_order_shipment`); data generator and load pipeline updated
- Docs: [source-modeler-overview.adoc](docs/source-modeler-overview.adoc), [getting-started-retail.adoc](docs/getting-started-retail.adoc), [datavault-source.adoc](docs/datavault-source.adoc), [retail-example/README.md](retail-example/README.md)

### Update resource definition group: load-overview reports

- Propagate `DV_WORKFLOW_EXECUTION_ID` / started-at onto the action and programmatic child DV/BV/DM updates so `load_run.workflow_execution_id` is set and **Markdown/HTML load overview** reports write after the wave
- Clearer **ModelFailed** log detail (summarize child errors that were previously buried earlier in the log)
- Docs: [update-resource-definition-group-action.adoc](docs/update-resource-definition-group-action.adoc)

### Metadata harvesting (#112)

- **Harvest source metadata** workflow action: connection-batched live discovery, OPS history (`schema_harvest_run` / `subject` / `field` / `fk` / `change`), Markdown reports, variable `DV_SCHEMA_HARVEST_RUN_ID`
- Schema gate compare mode **`HARVEST_RUN`** reuses harvest without rediscovering sources; retail `run-retail-update-models.hwf` chain is harvest → validate → quality → update
- Harvest history GUI (resource definition group + catalog subject timeline) with changes / field snapshot drill-down
- Model-check / load path can prefer last harvest DISCOVERED layouts for detailed type checking
- PK drift and FK inventory (optional catalog FK contract; live-only FKs are INFO until applied)
- **Apply harvest to catalog…** and **Generate .hsm from harvest…** on the resource definition group editor
- Integer family equivalence for source field metadata (avoids false length drift across SMALLINT/INTEGER/BIGINT)
- Docs: [metadata-harvesting.adoc](docs/metadata-harvesting.adoc), screenshots under `docs/images/`

## [0.7.0] — 2026-08-05

Requires **Apache Hop 2.19.0** and **Java 21**.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v0.7.0/hop-datavault-0.7.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/apache/hop/hop-datavault/0.7.0/hop-datavault-0.7.0.zip) (`org.apache.hop:hop-datavault:0.7.0`)

### Optional load cycle ID (#111)

- Optional **Store load cycle ID** on DV / BV / dimensional model configuration (default off)
- When enabled, every managed target table layout includes an integer audit column (default `LOAD_CYCLE_ID`)
- Each Data Vault / Business Vault / Dimensional Update allocates the next ID from a durable control table on the model target database (default `dv_load_cycle`) and stamps that value on all rows written in the run
- Workflow variable `DV_LOAD_CYCLE_ID` is set for the allocated value; generated pipelines inject a Constant integer field
- Docs: [datavault-configuration.adoc](docs/datavault-configuration.adoc)

### Composite hub business keys (multi-source-field → one vault BK column)

- Model a hub business key as **one physical vault column** composed from ordered **source parts** (`composite=Y` + `sourceFieldNames`), with dual-read of legacy multipartite vault columns and single-field mappings
- Hub DDL/load: compose stored BK with business key delimiter / trim / null placeholder; default **hash over parts** (optional hash content suffix is hash-only — VaultSpeed-style trailing `#` parity); optional **Hash composed business key** config flag
- Satellites and links map ordered source parts for parent/hub hash calculation only — they do **not** store the composed BK column
- Check model: part counts, multi-source consistency, link/sat parent-key length
- GUI: hub Keys composite column + multi-part source fields; satellite parent-key defaults/hints; link hub source mapping multi-part rows
- Integration suite `tests/composite-hub-bk/`: EXT two-part feed → `hub_burger` (`IKL#12278170`) + VS-style hash (`parts + #` + trailing `#`), satellite parent parts; wired into `run-tests.hwf` / SQL Server orchestrator
- Bundle `hop-transform-concatfields` in the plugin assembly (required for generated compose steps)
- Docs: [dv-hub.adoc](docs/dv-hub.adoc#composite-hub-business-keys), [dv-satellite.adoc](docs/dv-satellite.adoc), [dv-link.adoc](docs/dv-link.adoc), [datavault-configuration.adoc](docs/datavault-configuration.adoc), [feature-overview.adoc](docs/feature-overview.adoc); AI schema notes in [docs/ai-file-schemas/models/hdv.md](docs/ai-file-schemas/models/hdv.md)

### Optional satellite record-source column (VaultSpeed)

- Per-satellite **Store record source indicator** (default on) — uncheck to omit the physical source-indicator column from satellite (and STS) DDL and loads
- Model check no longer requires a feed source indicator when the satellite does not store the column; catalog feed binding remains required
- Business Vault SCD2 injects a constant record-source value (leg indicator / satellite name) when reading such satellites
- GUI checkbox on the satellite General tab; docs: [dv-satellite.adoc](docs/dv-satellite.adoc)

### AI file-schema pack for external agents

- `docs/ai-file-schemas/`: purpose markdown + relaxed XSD for `.hdv` / `.hbv` / `.hdm` / `.hsm`, JSON Schema for plugin metadata and catalog record definitions, samples and cross-reference guide (for Gemini and other external AIs)

### Catalog, model check, and GUI polish

- Catalog and data type validation refinements; SingleStore false type/length rediscovery diffs reduced
- Model check: database connection caching and progress bar
- Defer lineage and catalog source loads when opening model table dialogs
- **Open in catalog** action on the satellite record-source field
- Resource definition group editor performance with large model lists
- **MODELS** architecture export from resource definition groups
- Unicode EDW target checks globally configurable; binary fields shown as hex in plugin Show Rows previews
- Coach and metrics panels closed by default in modelers
- Record Definition Output improvements (physical table mapping + docs)
- Link table performance improvements

## [0.6.0] — 2026-08-03

Requires **Apache Hop 2.19.0** and **Java 21**.

Older Hop **2.18.x** (including 2.18.1) is **not** supported for 0.6.0.

**Downloads:** [GitHub release zip](https://github.com/ProjectDataHopper/hopper-edw/releases/download/v0.6.0/hop-datavault-0.6.0.zip) · [Data Hopper Nexus](https://repository.data-hopper.com/repository/hop-community-plugins/org/apache/hop/hop-datavault/0.6.0/hop-datavault-0.6.0.zip) (`org.apache.hop:hop-datavault:0.6.0`)

### Metadata note — linked tables vs reference tables

In **0.6.0**, canvas **cross-model pointers** and **hub aliases** are stored as **linked tables**:

| Concept | `tableType` (saved) | Java type | Meaning |
|---------|---------------------|-----------|---------|
| **Linked table** | `LINKED_TABLE` | `DvLinkedTable` | Pointer / hub alias into another table or model (UI: *Add Linked Hub / Link / Satellite*) |
| **Reference table** | `REFERENCE` | `DvReferenceTable` | Physical vault **code/catalog** table (`ref_*`), natural keys + load audit, **no** hub hash |

**Compatibility:** existing `.hdv` files that used `TABLE_REFERENCE` still **load** (dual-read). On the next **save**, they are rewritten as `LINKED_TABLE`. This rename avoids confusion with physical **Reference tables** (#110). Docs: [dv-cross-model-references.adoc](docs/dv-cross-model-references.adoc).

### Reference tables (#110)

- First-class **Reference table** object on the raw Data Vault canvas: natural-key code/catalog tables with DV load audit columns (no hub hash keys or satellite hashdiff)
- GUI: add/edit dialog, icon, help topic; load mode **FULL_REPLACE** (delete+insert) with database and CSV source pipeline builders
- Catalog type, lineage, DDL, Data Vault Update execution, and multi-source workflow wiring
- Integration suite `tests/reference-table/` (golden `ref_country` two-wave load)
- Design notes: [docs/plans/dv-reference-tables-plan.md](docs/plans/dv-reference-tables-plan.md)

### Linked tables (rename from “table reference”)

- Canvas pointers / hub aliases are **linked tables** (`LINKED_TABLE` / `DvLinkedTable`)
- User language: **Add Linked Hub / Linked Link / Linked Satellite**; canvas badge `(linked)` (aliases stay `(alias)`)
- Dual-read of legacy `TABLE_REFERENCE`; save rewrites as `LINKED_TABLE`

### Cross-engine ORDER BY COLLATE (#108)

- Do not apply a SQL Server bridge collation (e.g. `French_CI_AS`) on PostgreSQL `ORDER BY` (or Postgres ICU/locale names on SQL Server) when source and target engines differ
- Same-engine remediation (SQL Server↔SQL Server, PostgreSQL↔PostgreSQL) is unchanged
- Fixes hub/satellite/link update SQL that failed with `collation "French_CI_AS" for encoding "UTF8" does not exist` on Postgres targets fed from SQL Server sources

### Source modeler (`.hsm`) and composite feeds (#105)

- New visual **source modeler** (`.hsm`): tables, PK/FK import, relationships, multi-table **source queries**, notes, ELK layout, undo/clipboard parity with other modelers
- Query builder: joins (relationship or explicit keys), projection, WHERE, generation mode AUTO/SQL/PIPELINE, SQL preview and row preview
- **COMPOSITE** catalog `DV_SOURCE`: publish queries with field layout + pointer to `.hsm` query; optional cached SQL
- Hub / link / satellite pipeline builders consume composite sources (single-connection SQL subquery or Merge Join pipeline injection)
- DV canvas action **Compose multi-table source…**; source-model toolbar/context **Publish to catalog**
- Retail sample: `retail-example/models/source-tables-crm.hsm` (query **All customer info** → `feed_customer_enriched`)
- Docs: [source-modeler-overview.adoc](docs/source-modeler-overview.adoc)

### Project and metadata search (#106)

- Opt `.hsm` / `.hdv` / `.hbv` / `.hdm` into Hop 2.19 project search via `CAPABILITY_SEARCH` and `createSearchable()`
- Content analysers for models and plugin metadata (resource definition group, catalog connection, execution metrics, quality rule set)
- Open search results navigate to the model and select/edit the matching table or source query when available
- Docs: [search.adoc](docs/search.adoc)

### Architecture export to Draw.io (#104)

- Derived **SOLUTION**, **DATA inventory**, and aggregated **MODEL** layer diagrams
- MODEL export unions all `.hdv` → `data-vault.drawio`, all `.hbv` → `business-vault.drawio`, all `.hdm` → `dimensional.drawio`
- CLI / action: `hop architecture-export` (`--also-data`, `--also-models`)
- Docs: [architecture-export.adoc](docs/architecture-export.adoc)

### Hub aliases — same physical hub twice on a link (#103)

- Same-model **hub aliases** (linked table with optional role `hashKeyFieldName`) so a link can participate one physical hub more than once
- Canvas **Add Hub alias**; link dialog, DDL, load pipelines, special records, optional FKs
- Integration: `tests/hub-alias-role-playing/`; retail sample `hub_sales_rep` + `hub_secondary_rep` + `lnk_order_rep`

### Satellite parent key source fields (DV2 independent feeds)

- Hub owns logical business keys and hash order; hub satellites may list **ordered source field names** (`parentKeySourceFields`) when names differ from hub BKs
- Satellite dialog tab **Parent key source fields**
- Docs: [dv-satellite.adoc](docs/dv-satellite.adoc), [dv-hub.adoc](docs/dv-hub.adoc)

### Update resource definition group action

- Workflow action **Update resource definition group** runs every DV / BV / DM model on a resource definition group
- Optional **Manage vault update metrics (Begin/End)**; open referenced models from the canvas
- Docs: [update-resource-definition-group-action.adoc](docs/update-resource-definition-group-action.adoc)

### SQL Server string length / Unicode (issue #91 follow-up)

- Model lengths remain **characters**; vault SQL Server DDL still creates UTF-8 **`VARCHAR(n×3)`**
- Field-mapping overflow uses `effectiveStringCapacity` (capacity matches vault DDL)
- Catalog/CRM staging CREATE does **not** apply vault UTF-8 length expansion

### Hop 2.19 platform requirements

- Development and runtime target is **Apache Hop 2.19.0**
- Enables database-backed execution information (e.g. OPS `hop_executions`), BINARY hash key sorting ([apache/hop#7346](https://github.com/apache/hop/issues/7346)), and Hop Marketplace install
- Markdown notes on DV/BV/DM model canvases (Hop 2.19 note API)
- Apache snapshots repository `updatePolicy=always` for reliable CI resolution of Hop SNAPSHOTs

### Stability and tooling

- Canvas SVG icon cache / SWT handle-leak hardening (`ModelGraphSvgIconCache`; reflective `SwtGc#getNativeGc` for mixed hop-ui snapshots)
- FILE catalog mkdir when `PROJECT_HOME` is unresolved
- Docker test image freshness: rebuild `docker-hop:latest` when `target/hopper-edw-*.zip` is newer than the image

## [0.5.0] — 2026-07-30

Requires **Apache Hop 2.18.1** and **Java 21**.

### OpenLineage / Marquez lineage export (#101)

- New workflow action **Export data lineage** emits model-derived OpenLineage COMPLETE events for DV/BV/DM tables (table + optional column lineage)
- Destinations: folder (one JSON file per table + summary) and/or HTTP POST to OpenLineage endpoints (Marquez, Collibra OL-compatible)
- Configurable **job** and **dataset** namespaces
- Physical location facets: standard `dataSource` plus `hop_location` (database connection/schema/table, CSV/Parquet folder+mask, Iceberg catalog location)
- Dimension aliases (role-playing dims) keep logical dataset identity and **symlink** to the shared physical dimension (e.g. `d_shipping_date` → `d_date`)
- Marquez-safe `dataSource.uri` encoding (spaces / unresolved `${variables}`) so failed POSTs no longer abort mid-export when **Fail on HTTP error** is enabled
- Optional operational enrichment from `load_pipeline_metric`
- Local stack: `./scripts/run-marquez.sh` and `scripts/docker/compose.marquez.yml` (API :5001, UI :3001)
- Retail sample: `send-lineage-to-marquez.hwf`, env vars `MARQUEZ_API` / `MARQUEZ_NAMESPACE_*`
- Docs and screenshots: [docs/openlineage-export.adoc](docs/openlineage-export.adoc)

### Optional primary and foreign keys in model DDL (#92)

- Two **optional, default-off** model configuration checkboxes on DV (`.hdv`), BV (`.hbv`), and DM (`.hdm`): **Generate primary keys in DDL** and **Generate foreign keys in DDL**
- CREATE TABLE only (no ALTER retrofit of constraints on existing tables)
- DV PK rules: hub/link hash key; satellite parent hash + multi-active driving key + load date
- DV FK rules: link → hubs, satellite/STS → parent hub or link
- BV PK for SCD2 grain + `valid_from` and PIT hash + snapshot date; FK to DV only when BV and DV share the same target database
- DM PK for dimension/junk surrogate keys and bridge composites; FK for fact/bridge roles and dimension outriggers (facts have no PK in this release)
- Foreign keys are skipped on SingleStore (and any engine treated as non-FK-capable); primary keys still apply when enabled
- Enabling foreign keys also emits primary keys on parent tables that are referenced
- Multi-source hubs/links: serial workflow generation so sources for the same table no longer race under parallel bulk load
- Link CDC target ordering for STRING/HEX hash keys matches Hop SortRows (collation-safe automatic strategy)
- Integration: drop scripts not blocked by BV views on shared Vault DB

### Resource definition validation and catalog-safe remediation (#83)

- Design-time **Validate sources** options dialog (baseline, check axes, optional report path)
- Validation results master-detail; remediation via **Remediation proposals…**
- Length remediation expands DV satellite attributes, BV SCD2 mapped columns, and DM SQL-sourced columns **from the catalog field length** (catalog never rewritten)
- Multi-table remediation package: SQL script + Hop workflow under the schema-remediation folder
- BV-mediated SQL lineage for free-form DM sources
- Read-only **Versions** tree in the Data Catalog perspective
- Docs and screenshots: [docs/resource-definition-validation.adoc](docs/resource-definition-validation.adoc)

### Portability / UX

- Issue #98: portable model and execution-map paths for cross-host projects
- Dark-mode note fills (dark orange / dark gray)
- Overview presentation and docs refresh

## [0.4.0] — 2026-07-29

Requires **Apache Hop 2.18.1** and **Java 21**.

### Source-to-target lineage (#97)

- Derive table- and field-level lineage from DV (`.hdv`), BV (`.hbv`), and DM (`.hdm`) models with structured reason codes
- **Lineage** tab on hub, link, satellite, BV SCD2, and dimensional table dialogs; **Lineage…** viewer for flat dialogs
- Explainable DDL: whenever update actions generate structure changes (including **Fail if DDL is needed**), log which mappings force the delta; Generate DDL shows the same explanation in the GUI
- Publish lineage sibling records under `hop/{project}/lineage/{dv|bv|dm}/{model}/` when models publish to the Data Catalog
- Lineage drift gate: **Validate resource definitions** compares current models to catalog lineage baselines (blocking renames without `USER_EXPLICIT_NAME`)
- Reverse lineage browser from **Resource definition group** (**Browse lineage…**): filter by source feed/field, multi-hop paths, open consumer model elements
- Fix Explorer multi-pane open for `.hdv` / `.hbv` / `.hdm` / `.hem` (public `getTabFolder()` API)
- Lineage tab layout: height scales with global zoom; outer margins
- Reverse browser: open correct model after `TableView` column sort

Documentation: [docs/source-to-target-lineage.adoc](docs/source-to-target-lineage.adoc)

### Data Vault / Business Vault / dimensional

- Issue #90: transactional links via dependent child keys
- Issue #81: separate DV and BV databases for incremental SCD2 and PIT
- Issue #91: expand SQL Server UTF-8 `VARCHAR` lengths for multi-byte data
- Issue #87: pipeline wall-clock timing on `load_pipeline_metric`
- Issue #85: document pure Type 2 BV SCD2 and hybrid Type 1/2 guidance

### Operations / build

- Jenkins/catalog fixture build fixes
- Reduced init logging

### Notes

- Catalog version tags and the **Validate resource definitions** schema gate remain as shipped in the **0.3.0** preview; this release adds **lineage** on top of that foundation.

## [0.3.0] — 2026-07-14

Preview release. See GitHub release notes for catalog version tags, schema impact simulation, and the CI/CD schema validation gate.

## [0.2.0] — 2026-07-12

Preview release. Dimensional modeler, execution maps, catalog-first sources, data quality foundations, multi-DB hardening.
