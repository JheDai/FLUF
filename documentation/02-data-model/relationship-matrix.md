# FLUFF — Relationship Matrix

**Document:** Relationship Matrix and Cardinalities  
**Version:** 1.0.0  
**Status:** Draft  
**Database:** PostgreSQL

---

## 1. Purpose

This document defines the relationships between FLUFF database entities, including:

- Relationship cardinality.
- Relationship optionality.
- Foreign key ownership.
- Referential integrity.
- Deletion and archival behavior.
- Organization-level data isolation.

It complements the Entity Relationship Model and Data Dictionary.

## 2. Relationship Conventions

### 2.1 Cardinality

| Notation | Meaning |
|---|---|
| 1:1 | One-to-one |
| 1:N | One-to-many |
| N:M | Many-to-many |
| 0..1 | Optional relationship |
| 1..1 | Mandatory single relationship |
| 0..N | Optional multiple relationship |
| 1..N | Mandatory one or more records |

### 2.2 Referential Integrity

The following deletion policies apply:

- **RESTRICT:** Prevent deletion while dependent records exist.
- **CASCADE:** Delete dependent records automatically. Use only for dependent configuration or detail records where deletion is safe.
- **SET NULL:** Preserve the dependent record while removing an optional reference.
- **SOFT DELETE / ARCHIVE:** Preserve the record and mark it inactive or archived.
- **NO DELETE:** Records are immutable or retained for legal, accounting, or audit reasons.

Physical deletion must not be used to remove posted accounting records, original electronic documents, or audit history.

### 2.3 Multi-Tenancy

Every relationship involving organization-owned data must preserve tenant ownership.

A foreign key alone does not guarantee that two related records belong to the same organization.

Where required, use composite foreign keys or equivalent database constraints to enforce organization consistency.

---

## 3. Identity and Access Management

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| organizations | organization_members | 1:N | Yes | organization_id | RESTRICT / ARCHIVE |
| users | organization_members | 1:N | Yes | user_id | RESTRICT / DEACTIVATE |
| organization_members | membership_roles | 1:N | Yes | organization_member_id | CASCADE |
| roles | membership_roles | 1:N | Yes | role_id | RESTRICT |
| roles | role_permissions | 1:N | Yes | role_id | CASCADE |
| permissions | role_permissions | 1:N | Yes | permission_id | RESTRICT |

### 3.1 Logical Many-to-Many Relationships

The following relationships are implemented through junction tables:

- Users N:M Organizations through `organization_members`.
- Organization memberships N:M Roles through `membership_roles`.
- Roles N:M Permissions through `role_permissions`.

### 3.2 Business Rules

1. A user may belong to multiple organizations.
2. An organization may have multiple users.
3. A user may have different roles in different organizations.
4. Access to an organization is granted through an active membership.
5. Revoking membership must not delete the organization's data.
6. A role cannot be deleted while it is assigned to memberships or referenced by protected records.
7. System permissions must be managed through controlled application procedures.

An accounting firm does not receive automatic access to client organizations. Each client organization grants access to specific user accounts through memberships and roles.

---

## 4. Subscription Management

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| plans | plan_features | 1:N | Yes | plan_id | CASCADE |
| organizations | subscriptions | 1:N | Yes | organization_id | RESTRICT |
| plans | subscriptions | 1:N | Yes | plan_id | RESTRICT |
| subscriptions | subscription_usage | 1:N | Yes | subscription_id | RESTRICT / ARCHIVE |

### 4.1 Business Rules

1. Every subscription belongs to exactly one organization.
2. Every subscription references exactly one plan.
3. A plan may be associated with multiple subscriptions.
4. A plan may define multiple features.
5. Usage records belong to one subscription.
6. Subscription cancellation does not delete organization data.
7. Subscription authorization and organization membership are independent concepts.

The initial implementation should enforce no more than one active subscription per organization unless a documented business requirement establishes otherwise.

---

## 5. DIAN Integration and Electronic Documents

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| organizations | external_connections | 1:N | Yes | organization_id | RESTRICT / ARCHIVE |
| organizations | import_jobs | 1:N | Yes | organization_id | NO DELETE |
| external_connections | import_jobs | 1:N | No | external_connection_id | SET NULL |
| users | import_jobs | 1:N | Yes | created_by_user_id | RESTRICT |
| import_jobs | electronic_documents | 1:N | No | import_job_id | NO DELETE |
| organizations | electronic_documents | 1:N | Yes | organization_id | NO DELETE |
| electronic_documents | electronic_document_files | 1:N | Yes | electronic_document_id | NO DELETE |
| electronic_documents | electronic_document_lines | 1:N | Yes | electronic_document_id | NO DELETE |
| electronic_documents | electronic_document_taxes | 1:N | Yes | electronic_document_id | NO DELETE |
| electronic_document_lines | electronic_document_taxes | 1:N | No | electronic_document_line_id | NO DELETE |
| electronic_documents | document_parties | 1:N | Yes | electronic_document_id | NO DELETE |
| electronic_documents | document_validation_results | 1:N | Yes | electronic_document_id | NO DELETE |

### 5.1 Business Rules

1. An organization may have multiple external connections.
2. An organization may execute multiple import jobs.
3. An import job may process multiple electronic documents.
4. An electronic document may exist without an import job when it is uploaded through another authorized ingestion mechanism.
5. Every electronic document belongs to exactly one organization.
6. Every electronic document may contain multiple lines, taxes, parties, files, and validation results.
7. A tax record may be associated with a document line or with the document as a whole.
8. A document line and its tax record must belong to the same electronic document.
9. Original XML files must be retained and protected against unauthorized modification.
10. Reprocessing a document must preserve its original identity and ingestion history.

### 5.2 Document Identity and Deduplication

Document deduplication must be enforced within the appropriate organization and document identity scope.

The implementation must consider:

- Issuer tax identification.
- Document type.
- Document number.
- CUFE or CUDE, when applicable.
- Source system.

The final unique constraints must be defined after validating the DIAN document types and identification rules.

---

## 6. Accounting Core

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| organizations | charts_of_accounts | 1:N | Yes | organization_id | RESTRICT |
| charts_of_accounts | accounts | 1:N | Yes | chart_of_accounts_id | RESTRICT |
| accounts | accounts | 1:N | No | parent_account_id | RESTRICT |
| organizations | accounting_periods | 1:N | Yes | organization_id | RESTRICT |
| organizations | journal_entries | 1:N | Yes | organization_id | NO DELETE |
| accounting_periods | journal_entries | 1:N | Yes | accounting_period_id | RESTRICT |
| users | journal_entries | 1:N | Yes | created_by_user_id | RESTRICT |
| users | journal_entries | 1:N | No | posted_by_user_id | SET NULL only if historical actor identity remains preserved elsewhere |
| journal_entries | journal_entry_lines | 1:N | Yes | journal_entry_id | CASCADE only while entry is draft |
| accounts | journal_entry_lines | 1:N | Yes | account_id | RESTRICT |
| journal_entries | journal_entry_sources | 1:N | Yes | journal_entry_id | NO DELETE |
| electronic_documents | journal_entry_sources | 1:N | No | electronic_document_id | NO DELETE |
| journal_entries | journal_entries | 1:0..1 | No | reversed_entry_id | RESTRICT |

### 6.1 Business Rules

1. An organization may have multiple charts of accounts.
2. Every account belongs to exactly one chart of accounts.
3. Accounts may form a hierarchical structure through `parent_account_id`.
4. Parent and child accounts must belong to the same chart.
5. An organization may have multiple accounting periods.
6. Every journal entry belongs to one organization and one accounting period.
7. Every journal entry must contain at least two lines before posting.
8. Every journal entry line references exactly one account.
9. Every journal entry must balance before posting.
10. A journal entry may have multiple source references.
11. An electronic document may be associated with one or more accounting entries when the accounting workflow requires separate entries.
12. A posted journal entry cannot be physically deleted or silently modified.

### 6.2 Accounting Integrity

The following conditions must be enforced during posting:

- The accounting period belongs to the same organization as the journal entry.
- The account belongs to a chart owned by the same organization.
- The account is valid for posting.
- Debit and credit totals are equal.
- The accounting period is open.
- The posting transaction is atomic.

A reversal must create a new accounting entry referencing the original entry through an explicit reversal relationship.

**Pending schema addition:** The current data dictionary does not yet define that reversal relationship. Add `reversed_entry_id` to `journal_entries`, nullable and self-referencing, with a unique constraint if each entry may be reversed only once.

---

## 7. Financial Statement Engine

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| statement_templates | statement_template_versions | 1:N | Yes | statement_template_id | RESTRICT |
| statement_template_versions | statement_items | 1:N | Yes | template_version_id | RESTRICT |
| statement_items | statement_items | 1:N | No | parent_item_id | RESTRICT |
| accounts | account_mappings | 1:N | Yes | account_id | RESTRICT |
| statement_items | account_mappings | 1:N | Yes | statement_item_id | RESTRICT |
| organizations | statement_runs | 1:N | Yes | organization_id | NO DELETE |
| statement_template_versions | statement_runs | 1:N | Yes | template_version_id | RESTRICT |
| users | statement_runs | 1:N | Yes | created_by_user_id | RESTRICT |
| statement_runs | statement_run_lines | 1:N | Yes | statement_run_id | CASCADE only before finalization |
| statement_items | statement_run_lines | 1:N | Yes | statement_item_id | RESTRICT |

### 7.1 Logical Many-to-Many Relationship

Accounts N:M Statement Items through `account_mappings`.

### 7.2 Business Rules

1. A statement template may have multiple versions.
2. A template version may contain multiple statement items.
3. Statement items may form a hierarchy.
4. An account may map to multiple statement items where the reporting rules permit it.
5. A statement item may receive values from multiple accounts.
6. A statement run references one immutable template version.
7. A statement run preserves its calculated values and calculation details.
8. Published template versions must not be modified in place.

---

## 8. Financial Modeling Engine

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| organizations | financial_models | 1:N | Yes | organization_id | RESTRICT / ARCHIVE |
| users | financial_models | 1:N | Yes | created_by_user_id | RESTRICT |
| financial_models | financial_model_versions | 1:N | Yes | financial_model_id | RESTRICT |
| financial_model_versions | financial_model_scenarios | 1:N | Yes | financial_model_version_id | RESTRICT |
| financial_model_versions | model_executions | 1:N | Yes | financial_model_version_id | NO DELETE |
| financial_model_scenarios | model_executions | 1:N | Yes | financial_model_scenario_id | RESTRICT |
| users | model_executions | 1:N | Yes | created_by_user_id | RESTRICT |
| model_executions | model_execution_results | 1:N | Yes | model_execution_id | NO DELETE |

### 8.1 Business Rules

1. A financial model belongs to one organization.
2. A financial model may have multiple versions.
3. A model version may have multiple scenarios.
4. A model version may have multiple executions.
5. Every execution must reference exactly one scenario belonging to the same model version.
6. An execution may generate multiple results.
7. Published versions must be immutable.
8. Executions must preserve the versions and input values used to calculate results.
9. Financial model execution must not modify posted accounting records.

---

## 9. Variable and Formula Management

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| organizations | variables | 1:N | Yes | organization_id | RESTRICT / ARCHIVE |
| variables | variable_versions | 1:N | Yes | variable_id | RESTRICT |
| variable_versions | variable_values | 1:N | Yes | variable_version_id | NO DELETE for historical values |
| organizations | variable_values | 1:N | Yes | organization_id | RESTRICT |
| financial_model_versions | model_variable_bindings | 1:N | Yes | financial_model_version_id | RESTRICT |
| variables | model_variable_bindings | 1:N | Yes | variable_id | RESTRICT |
| organizations | formulas | 1:N | Yes | organization_id | RESTRICT / ARCHIVE |
| formulas | formula_versions | 1:N | Yes | formula_id | RESTRICT |
| formula_versions | formula_inputs | 1:N | Yes | formula_version_id | RESTRICT |
| variables | formula_inputs | 1:N | Yes | variable_id | RESTRICT |

### 9.1 Logical Many-to-Many Relationships

- Financial model versions N:M Variables through `model_variable_bindings`.
- Formula versions N:M Variables through `formula_inputs`.

### 9.2 Business Rules

1. A variable belongs to one organization.
2. A variable may have multiple versions.
3. A variable version may contain multiple historical values.
4. A model version may bind multiple variables.
5. A variable may be used by multiple model versions within its authorized organization scope.
6. A formula may have multiple versions.
7. A formula version may have multiple input variables.
8. Formula inputs must be compatible with the formula's declared input and output types.
9. Variable values must comply with their declared data type, unit, and temporal nature.
10. Historical variable values must not be overwritten without preserving their history.

---

## 10. Dependency Management

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| financial_model_versions | model_nodes | 1:N | Yes | financial_model_version_id | RESTRICT |
| variables | model_nodes | 1:N | No | variable_id | RESTRICT |
| formula_versions | model_nodes | 1:N | No | formula_version_id | RESTRICT |
| model_nodes | dependency_edges | 1:N | Yes | source_node_id | RESTRICT |
| model_nodes | dependency_edges | 1:N | Yes | target_node_id | RESTRICT |

### 10.1 Business Rules

1. Each model node belongs to one model version.
2. A node references exactly one underlying variable or formula version, according to its type.
3. A dependency edge connects two nodes.
4. Both nodes must belong to the same model version.
5. Self-referencing dependencies are prohibited.
6. Duplicate edges are prohibited.
7. Cycles are prohibited.
8. Dependency validation and execution ordering are managed by the Dependency Engine.

The dependency graph is authoritative for calculation execution. Visual positioning must not determine calculation order.

---

## 11. Model Connections Canvas

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| financial_model_versions | model_canvases | 1:N | Yes | financial_model_version_id | CASCADE if unpublished and unused |
| model_canvases | canvas_nodes | 1:N | Yes | model_canvas_id | CASCADE |
| model_nodes | canvas_nodes | 1:N | Yes | model_node_id | RESTRICT |
| model_canvases | canvas_edges | 1:N | Yes | model_canvas_id | CASCADE |
| dependency_edges | canvas_edges | 1:N | Yes | dependency_edge_id | RESTRICT |

### 11.1 Business Rules

1. A model version may have multiple canvases.
2. A canvas may display multiple model nodes.
3. A canvas node references one logical model node.
4. A canvas edge references one dependency edge.
5. A canvas may only display nodes and dependencies belonging to its model version.
6. Removing a visual element must not remove the underlying financial calculation.
7. Canvas layout and visual configuration are presentation data, not accounting data.

---

## 12. Cash Flow

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| organizations | cash_flow_categories | 1:N | Yes | organization_id | RESTRICT |
| accounts | cash_flow_account_mappings | 1:N | Yes | account_id | RESTRICT |
| cash_flow_categories | cash_flow_account_mappings | 1:N | Yes | cash_flow_category_id | RESTRICT |
| organizations | cash_flow_runs | 1:N | Yes | organization_id | NO DELETE |
| users | cash_flow_runs | 1:N | Yes | created_by_user_id | RESTRICT |
| cash_flow_runs | cash_flow_run_lines | 1:N | Yes | cash_flow_run_id | NO DELETE |
| cash_flow_categories | cash_flow_run_lines | 1:N | Yes | cash_flow_category_id | RESTRICT |

### 12.1 Logical Many-to-Many Relationship

Accounts N:M Cash Flow Categories through `cash_flow_account_mappings`.

### 12.2 Business Rules

1. Cash flow categories belong to one organization.
2. Accounts may map to cash flow categories according to the reporting configuration.
3. A cash flow run belongs to one organization.
4. A cash flow run may contain multiple calculated lines.
5. Actual, budgeted, and projected cash flow must remain distinguishable.
6. Actual cash flow must derive from accounting evidence, not from an invoice's gross amount alone.
7. Projected cash flow may derive from financial models and assumptions.
8. Cash flow calculations must preserve their source and calculation trace.

---

## 13. Analytics and Dashboards

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| organizations | dashboards | 1:N | Yes | organization_id | RESTRICT / ARCHIVE |
| users | dashboards | 1:N | Yes | created_by_user_id | RESTRICT |
| dashboards | dashboard_widgets | 1:N | Yes | dashboard_id | CASCADE |

### 13.1 Business Rules

1. A dashboard belongs to one organization.
2. A dashboard may contain multiple widgets.
3. A widget belongs to exactly one dashboard.
4. Widget configuration must not bypass organization-level authorization.
5. Dashboard deletion must not delete accounting or financial model data.

---

## 14. Audit and Traceability

| Parent Entity | Child Entity | Cardinality | Mandatory on Child | Foreign Key | Deletion Policy |
|---|---|---|---|---|---|
| organizations | audit_events | 1:N | No | organization_id | NO DELETE |
| users | audit_events | 1:N | No | actor_user_id | NO DELETE |

### 14.1 Business Rules

1. Audit events may be associated with an organization.
2. System-level events may have no organization.
3. An audit event may reference an actor user.
4. An audit event must preserve its historical actor identifier and event data.
5. Audit events are append-only.
6. Audit history must remain available after membership revocation or user deactivation.

---

## 15. Cross-Organization Integrity Matrix

The following relationships require explicit tenant consistency checks.

| Source | Target | Required Rule |
|---|---|---|
| organization_members | users | User identity is global; membership grants organization access |
| organization_members | organizations | Membership belongs to exactly one organization |
| subscriptions | organizations | Subscription organization must match the organization being billed |
| import_jobs | external_connections | Both must belong to the same organization |
| electronic_documents | import_jobs | Both must belong to the same organization |
| journal_entries | accounting_periods | Same organization |
| journal_entry_lines | accounts | Account belongs to the entry's organization's chart |
| statement_runs | organizations | Run belongs to one organization |
| statement_runs | statement_template_versions | Template version must be authorized for the organization |
| financial_models | organizations | Model belongs to one organization |
| model_variable_bindings | variables | Variable must be accessible to the model's organization |
| formulas | organizations | Formula belongs to one organization |
| model_nodes | variables | Variable must be accessible to the model's organization |
| model_nodes | formula_versions | Formula must be accessible to the model's organization |
| dependency_edges | model_nodes | Both nodes belong to the same model version |
| canvas_nodes | model_nodes | Node belongs to the canvas's model version |
| canvas_edges | dependency_edges | Dependency belongs to the canvas's model version |
| cash_flow_runs | cash_flow_categories | Category belongs to the run's organization |
| dashboards | organizations | Dashboard belongs to one organization |

These requirements must be implemented through composite foreign keys, database constraints, or controlled transactional services as appropriate.

---

## 16. Referential Integrity and Deletion Policy

### 16.1 Records That Must Not Be Physically Deleted

- Posted journal entries.
- Journal entry lines belonging to posted entries.
- Original electronic documents.
- Original XML files and their integrity metadata.
- Document validation history.
- Model execution history.
- Finalized financial statement runs.
- Cash flow calculation history.
- Audit events.

### 16.2 Records Eligible for Controlled Deletion

Subject to authorization and dependency validation:

- Draft journal entries.
- Unpublished model configurations.
- Unused canvas layouts.
- Draft dashboard configurations.
- Unused formula drafts.
- Unused subscription feature configurations.

### 16.3 Deactivation

Where a record must remain historically available but no longer be selectable, use status or archival fields instead of physical deletion.

---

## 17. Required Schema Corrections

The current Data Dictionary requires the following additions or refinements before implementation:

1. Add `reversed_entry_id` to `journal_entries` to reference the original entry being reversed.
2. Define explicit organization-consistency constraints for relationships involving tenant-owned entities.
3. Define how statement templates are assigned or made available to organizations.
4. Define how system variables and organization-owned variables coexist, if global variables are required.
5. Define a reproducible execution-input snapshot for `model_executions`.
6. Ensure a `model_node` references exactly one valid target according to `node_type`.
7. Define whether `canvas_edges` can reference only dependencies from the same model version.
8. Define the exact behavior of historical user references when a user is deactivated or their personal data is subject to deletion obligations.

These changes must be reflected in the Data Dictionary and ER Model.

---

## 18. Implementation Requirements

The database implementation must:

- Use explicit foreign keys.
- Define unique constraints for junction tables.
- Enforce tenant ownership.
- Use restrictive deletion policies for historical financial records.
- Apply cascading deletion only to safe dependent configuration.
- Validate accounting invariants transactionally.
- Preserve immutable historical versions and execution results.
- Use Alembic migrations to track schema changes.
- Include integration tests for cross-organization access and referential integrity.

---

**End of Document**