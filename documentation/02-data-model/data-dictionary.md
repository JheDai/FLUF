# FLUFF — Data Dictionary

**Document:** Data Dictionary  
**Version:** 1.0.0  
**Status:** Draft  
**Database:** PostgreSQL  
**ORM:** SQLAlchemy

---

## 1. Purpose

This document defines the logical and physical data attributes of the FLUFF database.

For each entity, it specifies:

- Field name.
- PostgreSQL data type.
- Nullability.
- Default value, when applicable.
- Primary key and foreign key references.
- Unique constraints.
- Validation rules.
- Indexing considerations.

The data dictionary complements the Entity Relationship Model and provides the basis for database implementation.

## 2. Database Conventions

### 2.1 Naming

- Tables use plural `snake_case`.
- Columns use `snake_case`.
- Primary keys use `id`.
- Foreign keys use the referenced entity name followed by `_id`.
- Boolean fields use the `is_` or `has_` prefix when appropriate.
- Timestamps use `_at`.
- Dates use `_date`.
- Monetary values use explicit currency fields.

### 2.2 Standard Data Types

| PostgreSQL Type | Usage |
|---|---|
| UUID | Primary and foreign keys |
| VARCHAR(n) | Bounded text |
| TEXT | Unbounded text |
| BOOLEAN | Boolean values |
| SMALLINT | Small integer values |
| INTEGER | Integer values |
| BIGINT | Large integer values |
| NUMERIC(p,s) | Monetary and precision-sensitive values |
| DATE | Calendar dates |
| TIMESTAMPTZ | UTC-aware timestamps |
| JSONB | Structured configuration and metadata |
| BYTEA | Binary data only when relational storage is justified |

### 2.3 Standard Audit Fields

Where applicable, business and configuration entities should include:

| Field | Type | Nullable | Description |
|---|---|---|---|
| created_at | TIMESTAMPTZ | No | Creation timestamp |
| updated_at | TIMESTAMPTZ | No | Last modification timestamp |

These fields are not required on every detail or immutable historical table.

### 2.4 UUID Generation

Primary keys use UUID.

Recommended PostgreSQL generation strategy:

`gen_random_uuid()`

### 2.5 Monetary Precision

Monetary values use:

`NUMERIC(20,6)`

Currency codes use:

`VARCHAR(3)`

The application must apply currency-specific rounding rules when posting accounting entries and presenting reports.

### 2.6 Status Values

Status values must be validated through application enums or database constraints.

The exact allowed values must be centralized in the application rather than duplicated as arbitrary strings throughout the codebase.

---

## 3. Identity and Access Management

### 3.1 users

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| email | VARCHAR(254) | No | Unique; normalized |
| password_hash | TEXT | No | Secure password hash |
| full_name | VARCHAR(200) | No | User's full name |
| status | VARCHAR(30) | No | Account status |
| email_verified_at | TIMESTAMPTZ | Yes | Email verification |
| created_at | TIMESTAMPTZ | No | Creation timestamp |
| updated_at | TIMESTAMPTZ | No | Modification timestamp |

Indexes:
- UNIQUE(email)

### 3.2 organizations

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| legal_name | VARCHAR(250) | No | Legal name |
| trade_name | VARCHAR(250) | Yes | Commercial name |
| tax_identification_number | VARCHAR(50) | Yes | Tax identifier |
| organization_type | VARCHAR(30) | No | company / accounting_firm |
| country_code | VARCHAR(2) | No | ISO 3166-1 alpha-2 |
| status | VARCHAR(30) | No | Organization status |
| created_at | TIMESTAMPTZ | No | Creation timestamp |
| updated_at | TIMESTAMPTZ | No | Modification timestamp |

Indexes:
- INDEX(organization_type)
- INDEX(status)
- Consider UNIQUE(country_code, tax_identification_number), subject to tax identifier normalization and registration rules.

### 3.3 organization_members

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| user_id | UUID | No | FK → users.id |
| status | VARCHAR(30) | No | Membership status |
| joined_at | TIMESTAMPTZ | Yes | Membership activation |
| created_at | TIMESTAMPTZ | No | Creation timestamp |
| updated_at | TIMESTAMPTZ | No | Modification timestamp |

Constraints:
- UNIQUE(organization_id, user_id)
- INDEX(user_id)
- INDEX(organization_id, status)

### 3.4 roles

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| name | VARCHAR(100) | No | Role name |
| description | TEXT | Yes | Role description |
| is_system_role | BOOLEAN | No | System-defined role |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

### 3.5 permissions

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| code | VARCHAR(120) | No | Unique permission code |
| description | TEXT | Yes | Permission description |
| resource | VARCHAR(100) | No | Protected resource |
| action | VARCHAR(50) | No | Permitted action |

Constraints:
- UNIQUE(code)

### 3.6 role_permissions

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| role_id | UUID | No | FK → roles.id |
| permission_id | UUID | No | FK → permissions.id |

Constraints:
- UNIQUE(role_id, permission_id)

### 3.7 membership_roles

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_member_id | UUID | No | FK → organization_members.id |
| role_id | UUID | No | FK → roles.id |

Constraints:
- UNIQUE(organization_member_id, role_id)

---

## 4. Subscription Management

### 4.1 plans

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| name | VARCHAR(100) | No | Plan name |
| description | TEXT | Yes | Description |
| price | NUMERIC(20,6) | No | Subscription price |
| currency_code | VARCHAR(3) | No | ISO 4217 |
| billing_interval | VARCHAR(20) | No | Billing frequency |
| status | VARCHAR(30) | No | Plan status |

### 4.2 plan_features

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| plan_id | UUID | No | FK → plans.id |
| feature_code | VARCHAR(100) | No | Feature identifier |
| feature_value | JSONB | Yes | Feature configuration |
| limit_value | BIGINT | Yes | Numeric limit, if applicable |

Constraints:
- UNIQUE(plan_id, feature_code)

### 4.3 subscriptions

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| plan_id | UUID | No | FK → plans.id |
| status | VARCHAR(30) | No | Subscription status |
| starts_at | TIMESTAMPTZ | No | Start timestamp |
| current_period_start | TIMESTAMPTZ | No | Current billing period start |
| current_period_end | TIMESTAMPTZ | No | Current billing period end |
| canceled_at | TIMESTAMPTZ | Yes | Cancellation timestamp |

Indexes:
- INDEX(organization_id, status)
- INDEX(current_period_end)

### 4.4 subscription_usage

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| subscription_id | UUID | No | FK → subscriptions.id |
| metric_code | VARCHAR(100) | No | Usage metric |
| usage_value | NUMERIC(20,6) | No | Recorded usage |
| period_start | TIMESTAMPTZ | No | Period start |
| period_end | TIMESTAMPTZ | No | Period end |
| recorded_at | TIMESTAMPTZ | No | Recording timestamp |

Indexes:
- INDEX(subscription_id, metric_code, period_start)

---

## 5. DIAN Integration and Electronic Documents

### 5.1 external_connections

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| provider | VARCHAR(50) | No | External provider |
| connection_type | VARCHAR(50) | No | Integration type |
| status | VARCHAR(30) | No | Connection status |
| configuration_reference | TEXT | Yes | Reference to secure configuration |
| created_at | TIMESTAMPTZ | No | Creation timestamp |
| updated_at | TIMESTAMPTZ | No | Modification timestamp |

### 5.2 import_jobs

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| external_connection_id | UUID | Yes | FK → external_connections.id |
| created_by_user_id | UUID | No | FK → users.id |
| job_type | VARCHAR(50) | No | Import operation |
| status | VARCHAR(30) | No | Job status |
| started_at | TIMESTAMPTZ | Yes | Start timestamp |
| completed_at | TIMESTAMPTZ | Yes | Completion timestamp |
| processed_count | INTEGER | No | Processed documents |
| failed_count | INTEGER | No | Failed documents |
| error_summary | TEXT | Yes | Error summary |

Constraints:
- CHECK(processed_count >= 0)
- CHECK(failed_count >= 0)

Indexes:
- INDEX(organization_id, status)
- INDEX(created_at)

### 5.3 electronic_documents

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| import_job_id | UUID | Yes | FK → import_jobs.id |
| document_type | VARCHAR(50) | No | Electronic document type |
| document_number | VARCHAR(100) | No | Document number |
| issuer_tax_id | VARCHAR(50) | No | Issuer tax identifier |
| receiver_tax_id | VARCHAR(50) | No | Receiver tax identifier |
| issue_date | DATE | No | Issue date |
| due_date | DATE | Yes | Due date |
| currency_code | VARCHAR(3) | No | ISO 4217 |
| subtotal | NUMERIC(20,6) | No | Subtotal |
| tax_total | NUMERIC(20,6) | No | Tax total |
| total | NUMERIC(20,6) | No | Total |
| cufe | VARCHAR(128) | Yes | CUFE, when applicable |
| cude | VARCHAR(128) | Yes | CUDE, when applicable |
| validation_status | VARCHAR(30) | No | Validation status |
| processing_status | VARCHAR(30) | No | Processing status |

Indexes:
- INDEX(organization_id, issue_date)
- INDEX(organization_id, document_type, document_number)
- INDEX(cufe)
- INDEX(cude)

Deduplication:
- Use the organization and document identity to prevent duplicate ingestion.
- CUFE/CUDE uniqueness must be evaluated within the appropriate document and organization scope.
- Exact uniqueness rules must account for document types and source systems.

### 5.4 electronic_document_files

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| electronic_document_id | UUID | No | FK → electronic_documents.id |
| file_type | VARCHAR(30) | No | XML / PDF / other |
| storage_key | TEXT | No | Object storage reference |
| file_hash | VARCHAR(128) | No | Integrity hash |
| file_size | BIGINT | No | Size in bytes |
| uploaded_at | TIMESTAMPTZ | No | Upload timestamp |

Constraints:
- CHECK(file_size >= 0)
- INDEX(electronic_document_id)
- INDEX(file_hash)

### 5.5 electronic_document_lines

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| electronic_document_id | UUID | No | FK → electronic_documents.id |
| line_number | INTEGER | No | Line sequence |
| description | TEXT | No | Item description |
| quantity | NUMERIC(20,6) | No | Quantity |
| unit_price | NUMERIC(20,6) | No | Unit price |
| line_extension_amount | NUMERIC(20,6) | No | Line amount |
| item_code | VARCHAR(100) | Yes | External item code |

Constraints:
- UNIQUE(electronic_document_id, line_number)

### 5.6 electronic_document_taxes

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| electronic_document_id | UUID | No | FK → electronic_documents.id |
| electronic_document_line_id | UUID | Yes | FK → electronic_document_lines.id |
| tax_type | VARCHAR(50) | No | Tax classification |
| taxable_amount | NUMERIC(20,6) | No | Taxable base |
| tax_rate | NUMERIC(12,8) | Yes | Tax rate |
| tax_amount | NUMERIC(20,6) | No | Tax amount |

A tax record may represent a line-level or document-level tax. Application validation must ensure the referenced line belongs to the same document.

### 5.7 document_parties

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| electronic_document_id | UUID | No | FK → electronic_documents.id |
| party_role | VARCHAR(30) | No | Issuer / receiver / other |
| tax_identification_number | VARCHAR(50) | No | Tax identifier |
| legal_name | VARCHAR(250) | No | Legal name |
| identification_type | VARCHAR(30) | Yes | Identification type |
| address | TEXT | Yes | Address |
| country_code | VARCHAR(2) | Yes | Country code |

### 5.8 document_validation_results

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| electronic_document_id | UUID | No | FK → electronic_documents.id |
| validation_type | VARCHAR(50) | No | Validation category |
| validation_code | VARCHAR(100) | Yes | Validation identifier |
| severity | VARCHAR(20) | No | Severity |
| message | TEXT | No | Validation message |
| validated_at | TIMESTAMPTZ | No | Validation timestamp |

Indexes:
- INDEX(electronic_document_id, validated_at)

---

## 6. Accounting Core

### 6.1 charts_of_accounts

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| name | VARCHAR(150) | No | Chart name |
| accounting_framework | VARCHAR(50) | No | Accounting framework |
| currency_code | VARCHAR(3) | No | Default currency |
| is_active | BOOLEAN | No | Active status |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

### 6.2 accounts

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| chart_of_accounts_id | UUID | No | FK → charts_of_accounts.id |
| parent_account_id | UUID | Yes | FK → accounts.id |
| code | VARCHAR(50) | No | Account code |
| name | VARCHAR(200) | No | Account name |
| description | TEXT | Yes | Description |
| account_type | VARCHAR(30) | No | Account classification |
| normal_balance | VARCHAR(10) | No | debit / credit |
| is_active | BOOLEAN | No | Active status |
| level | SMALLINT | No | Hierarchy level |

Constraints:
- UNIQUE(chart_of_accounts_id, code)
- CHECK(level >= 1)
- INDEX(parent_account_id)

The application must validate that parent and child accounts belong to the same chart.

### 6.3 accounting_periods

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| name | VARCHAR(100) | No | Period name |
| start_date | DATE | No | Start date |
| end_date | DATE | No | End date |
| status | VARCHAR(30) | No | Period status |
| closed_at | TIMESTAMPTZ | Yes | Closure timestamp |

Constraints:
- CHECK(end_date >= start_date)
- INDEX(organization_id, start_date, end_date)

Overlapping periods must be prevented where the organization's accounting configuration requires non-overlapping periods.

### 6.4 journal_entries

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| accounting_period_id | UUID | No | FK → accounting_periods.id |
| created_by_user_id | UUID | No | FK → users.id |
| posted_by_user_id | UUID | Yes | FK → users.id |
| entry_number | VARCHAR(50) | No | Accounting entry number |
| entry_date | DATE | No | Accounting date |
| description | TEXT | No | Entry description |
| status | VARCHAR(30) | No | Draft / posted / reversed |
| total_debit | NUMERIC(20,6) | No | Debit total |
| total_credit | NUMERIC(20,6) | No | Credit total |
| posted_at | TIMESTAMPTZ | Yes | Posting timestamp |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

Constraints:
- CHECK(total_debit >= 0)
- CHECK(total_credit >= 0)
- UNIQUE(organization_id, entry_number)
- INDEX(organization_id, entry_date)
- INDEX(accounting_period_id, status)

The posting operation must validate balanced lines and accounting period status inside a transaction.

### 6.5 journal_entry_lines

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| journal_entry_id | UUID | No | FK → journal_entries.id |
| account_id | UUID | No | FK → accounts.id |
| line_number | INTEGER | No | Line sequence |
| description | TEXT | Yes | Line description |
| debit_amount | NUMERIC(20,6) | No | Debit |
| credit_amount | NUMERIC(20,6) | No | Credit |
| third_party_reference | VARCHAR(100) | Yes | External party reference |

Constraints:
- UNIQUE(journal_entry_id, line_number)
- CHECK(debit_amount >= 0)
- CHECK(credit_amount >= 0)
- CHECK(NOT (debit_amount > 0 AND credit_amount > 0))
- INDEX(account_id)

A journal entry must contain at least two valid lines before posting. The sum of debit and credit amounts must balance.

### 6.6 journal_entry_sources

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| journal_entry_id | UUID | No | FK → journal_entries.id |
| electronic_document_id | UUID | Yes | FK → electronic_documents.id |
| created_by_user_id | UUID | Yes | FK → users.id |
| source_type | VARCHAR(50) | No | Source classification |
| source_reference | TEXT | Yes | External or internal reference |
| reversed_entry_id | UUID | Yes | Self-reference to the journal entry being reversed. |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

At least one valid source reference must be provided according to `source_type`.

---

## 7. Financial Statement Engine

### 7.1 statement_templates

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| name | VARCHAR(150) | No | Template name |
| statement_type | VARCHAR(50) | No | Statement classification |
| accounting_framework | VARCHAR(50) | No | Framework |
| description | TEXT | Yes | Description |
| is_system_template | BOOLEAN | No | System template indicator |

### 7.2 statement_template_versions

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| statement_template_id | UUID | No | FK → statement_templates.id |
| version_number | INTEGER | No | Version sequence |
| status | VARCHAR(30) | No | Version status |
| effective_from | DATE | Yes | Effective date |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

Constraints:
- UNIQUE(statement_template_id, version_number)

### 7.3 statement_items

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| template_version_id | UUID | No | FK → statement_template_versions.id |
| parent_item_id | UUID | Yes | FK → statement_items.id |
| code | VARCHAR(100) | No | Item code |
| label | VARCHAR(200) | No | Display label |
| item_type | VARCHAR(30) | No | Section / line / total |
| display_order | INTEGER | No | Display sequence |
| calculation_method | VARCHAR(50) | No | Calculation rule |

Constraints:
- UNIQUE(template_version_id, code)

### 7.4 account_mappings

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| account_id | UUID | No | FK → accounts.id |
| statement_item_id | UUID | No | FK → statement_items.id |
| sign_multiplier | SMALLINT | No | 1 or -1 |
| effective_from | DATE | Yes | Start date |
| effective_to | DATE | Yes | End date |

Constraints:
- CHECK(sign_multiplier IN (-1, 1))
- INDEX(account_id)
- INDEX(statement_item_id)

Mapping validity and overlapping effective dates must be checked.

### 7.5 statement_runs

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| template_version_id | UUID | No | FK → statement_template_versions.id |
| created_by_user_id | UUID | No | FK → users.id |
| reporting_date | DATE | No | Reporting date |
| period_start | DATE | Yes | Period start |
| period_end | DATE | Yes | Period end |
| status | VARCHAR(30) | No | Execution status |
| executed_at | TIMESTAMPTZ | Yes | Execution timestamp |

### 7.6 statement_run_lines

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| statement_run_id | UUID | No | FK → statement_runs.id |
| statement_item_id | UUID | No | FK → statement_items.id |
| calculated_amount | NUMERIC(20,6) | No | Calculated amount |
| currency_code | VARCHAR(3) | No | ISO 4217 |
| calculation_details | JSONB | Yes | Calculation trace |

Constraints:
- UNIQUE(statement_run_id, statement_item_id)

---

## 8. Financial Modeling Engine

### 8.1 financial_models

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| created_by_user_id | UUID | No | FK → users.id |
| name | VARCHAR(200) | No | Model name |
| description | TEXT | Yes | Description |
| model_type | VARCHAR(50) | No | Model classification |
| status | VARCHAR(30) | No | Model status |
| created_at | TIMESTAMPTZ | No | Creation timestamp |
| updated_at | TIMESTAMPTZ | No | Modification timestamp |

### 8.2 financial_model_versions

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| financial_model_id | UUID | No | FK → financial_models.id |
| version_number | INTEGER | No | Version sequence |
| status | VARCHAR(30) | No | Version status |
| created_at | TIMESTAMPTZ | No | Creation timestamp |
| published_at | TIMESTAMPTZ | Yes | Publication timestamp |

Constraints:
- UNIQUE(financial_model_id, version_number)

### 8.3 financial_model_scenarios

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| financial_model_version_id | UUID | No | FK → financial_model_versions.id |
| created_by_user_id | UUID | No | FK → users.id |
| name | VARCHAR(150) | No | Scenario name |
| description | TEXT | Yes | Description |
| scenario_type | VARCHAR(30) | No | Scenario classification |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

### 8.4 model_executions

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| financial_model_version_id | UUID | No | FK → financial_model_versions.id |
| financial_model_scenario_id | UUID | No | FK → financial_model_scenarios.id |
| created_by_user_id | UUID | No | FK → users.id |
| execution_status | VARCHAR(30) | No | Execution status |
| started_at | TIMESTAMPTZ | Yes | Start timestamp |
| completed_at | TIMESTAMPTZ | Yes | Completion timestamp |
| execution_metadata | JSONB | Yes | Execution metadata |

The scenario must belong to the same model version referenced by the execution.

### 8.5 model_execution_results

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| model_execution_id | UUID | No | FK → model_executions.id |
| result_code | VARCHAR(120) | No | Result identifier |
| result_value | JSONB | No | Typed result representation |
| data_type | VARCHAR(30) | No | Result data type |
| unit_code | VARCHAR(50) | Yes | Unit |
| period_date | DATE | Yes | Result period |

JSONB allows different result data types, but values must be validated against `data_type`.

---

## 9. Variable and Formula Management

### 9.1 variables

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| code | VARCHAR(120) | No | Variable code |
| name | VARCHAR(200) | No | Variable name |
| description | TEXT | Yes | Description |
| data_type | VARCHAR(30) | No | Data type |
| nature | VARCHAR(30) | No | stock / flow / rate / quantity / date |
| unit_code | VARCHAR(50) | Yes | Unit |
| origin_type | VARCHAR(30) | No | manual / calculated / extracted |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

Constraints:
- UNIQUE(organization_id, code)

### 9.2 variable_versions

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| variable_id | UUID | No | FK → variables.id |
| version_number | INTEGER | No | Version sequence |
| data_type | VARCHAR(30) | No | Data type |
| nature | VARCHAR(30) | No | Variable nature |
| unit_code | VARCHAR(50) | Yes | Unit |
| effective_from | TIMESTAMPTZ | No | Effective timestamp |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

Constraints:
- UNIQUE(variable_id, version_number)

### 9.3 variable_values

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| variable_version_id | UUID | No | FK → variable_versions.id |
| organization_id | UUID | No | FK → organizations.id |
| period_start | DATE | Yes | Period start |
| period_end | DATE | Yes | Period end |
| value_numeric | NUMERIC(28,10) | Yes | Numeric value |
| value_text | TEXT | Yes | Text value |
| value_date | DATE | Yes | Date value |
| value_boolean | BOOLEAN | Yes | Boolean value |
| source_type | VARCHAR(30) | No | Value origin |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

Exactly one value column must be populated according to the variable's `data_type`.

Temporal validation must distinguish stock values from flow values and other temporal natures.

Indexes:
- INDEX(variable_version_id, period_start, period_end)
- INDEX(organization_id)

### 9.4 model_variable_bindings

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| financial_model_version_id | UUID | No | FK → financial_model_versions.id |
| variable_id | UUID | No | FK → variables.id |
| binding_type | VARCHAR(30) | No | Input / output / shared |
| is_required | BOOLEAN | No | Required indicator |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

Constraints:
- UNIQUE(financial_model_version_id, variable_id)

### 9.5 formulas

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| name | VARCHAR(200) | No | Formula name |
| description | TEXT | Yes | Description |
| output_data_type | VARCHAR(30) | No | Output type |
| output_unit_code | VARCHAR(50) | Yes | Output unit |
| status | VARCHAR(30) | No | Formula status |

### 9.6 formula_versions

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| formula_id | UUID | No | FK → formulas.id |
| version_number | INTEGER | No | Version sequence |
| expression | TEXT | No | Controlled formula expression |
| validation_status | VARCHAR(30) | No | Validation status |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

Constraints:
- UNIQUE(formula_id, version_number)

### 9.7 formula_inputs

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| formula_version_id | UUID | No | FK → formula_versions.id |
| variable_id | UUID | No | FK → variables.id |
| input_name | VARCHAR(120) | No | Formula input identifier |
| input_order | INTEGER | No | Input sequence |
| is_required | BOOLEAN | No | Required indicator |

Constraints:
- UNIQUE(formula_version_id, input_name)
- UNIQUE(formula_version_id, variable_id)

---

## 10. Dependency Management

### 10.1 model_nodes

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| financial_model_version_id | UUID | No | FK → financial_model_versions.id |
| variable_id | UUID | Yes | FK → variables.id |
| formula_version_id | UUID | Yes | FK → formula_versions.id |
| node_type | VARCHAR(30) | No | Node classification |
| node_code | VARCHAR(120) | No | Node identifier |
| name | VARCHAR(200) | No | Node name |
| configuration | JSONB | Yes | Node configuration |

Constraints:
- UNIQUE(financial_model_version_id, node_code)
- A node must reference exactly one valid target according to `node_type`.

### 10.2 dependency_edges

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| source_node_id | UUID | No | FK → model_nodes.id |
| target_node_id | UUID | No | FK → model_nodes.id |
| dependency_type | VARCHAR(30) | No | Dependency classification |
| created_at | TIMESTAMPTZ | No | Creation timestamp |

Constraints:
- CHECK(source_node_id <> target_node_id)
- UNIQUE(source_node_id, target_node_id)
- Both nodes must belong to the same model version.
- Cycles must be rejected by the dependency engine.

---

## 11. Model Connections Canvas

### 11.1 model_canvases

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| financial_model_version_id | UUID | No | FK → financial_model_versions.id |
| name | VARCHAR(150) | No | Canvas name |
| layout_configuration | JSONB | Yes | Global visual configuration |
| created_at | TIMESTAMPTZ | No | Creation timestamp |
| updated_at | TIMESTAMPTZ | No | Modification timestamp |

### 11.2 canvas_nodes

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| model_canvas_id | UUID | No | FK → model_canvases.id |
| model_node_id | UUID | No | FK → model_nodes.id |
| position_x | NUMERIC(12,4) | No | Horizontal position |
| position_y | NUMERIC(12,4) | No | Vertical position |
| width | NUMERIC(12,4) | Yes | Visual width |
| height | NUMERIC(12,4) | Yes | Visual height |
| visual_configuration | JSONB | Yes | Visual properties |

Constraints:
- UNIQUE(model_canvas_id, model_node_id)

### 11.3 canvas_edges

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| model_canvas_id | UUID | No | FK → model_canvases.id |
| dependency_edge_id | UUID | No | FK → dependency_edges.id |
| visual_configuration | JSONB | Yes | Visual properties |

Constraints:
- UNIQUE(model_canvas_id, dependency_edge_id)

---

## 12. Cash Flow

### 12.1 cash_flow_categories

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| code | VARCHAR(100) | No | Category code |
| name | VARCHAR(150) | No | Category name |
| category_type | VARCHAR(30) | No | Operating / investing / financing |
| description | TEXT | Yes | Description |

Constraints:
- UNIQUE(organization_id, code)

### 12.2 cash_flow_account_mappings

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| account_id | UUID | No | FK → accounts.id |
| cash_flow_category_id | UUID | No | FK → cash_flow_categories.id |
| effective_from | DATE | Yes | Effective start |
| effective_to | DATE | Yes | Effective end |

### 12.3 cash_flow_runs

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| created_by_user_id | UUID | No | FK → users.id |
| calculation_type | VARCHAR(30) | No | Actual / budgeted / projected |
| period_start | DATE | No | Start date |
| period_end | DATE | No | End date |
| status | VARCHAR(30) | No | Calculation status |
| executed_at | TIMESTAMPTZ | Yes | Execution timestamp |

### 12.4 cash_flow_run_lines

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| cash_flow_run_id | UUID | No | FK → cash_flow_runs.id |
| cash_flow_category_id | UUID | No | FK → cash_flow_categories.id |
| amount | NUMERIC(20,6) | No | Calculated amount |
| currency_code | VARCHAR(3) | No | ISO 4217 |
| period_date | DATE | No | Period |
| calculation_details | JSONB | Yes | Calculation trace |

---

## 13. Analytics and Dashboards

### 13.1 dashboards

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | No | FK → organizations.id |
| created_by_user_id | UUID | No | FK → users.id |
| name | VARCHAR(150) | No | Dashboard name |
| description | TEXT | Yes | Description |
| visibility | VARCHAR(30) | No | Visibility |
| created_at | TIMESTAMPTZ | No | Creation timestamp |
| updated_at | TIMESTAMPTZ | No | Modification timestamp |

### 13.2 dashboard_widgets

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| dashboard_id | UUID | No | FK → dashboards.id |
| widget_type | VARCHAR(50) | No | Widget classification |
| title | VARCHAR(150) | No | Widget title |
| configuration | JSONB | No | Widget configuration |
| position_x | NUMERIC(12,4) | No | Horizontal position |
| position_y | NUMERIC(12,4) | No | Vertical position |
| width | NUMERIC(12,4) | No | Width |
| height | NUMERIC(12,4) | No | Height |

---

## 14. Audit and Traceability

### 14.1 audit_events

| Field | Type | Nullable | Constraints / Description |
|---|---|---|---|
| id | UUID | No | PK |
| organization_id | UUID | Yes | FK → organizations.id |
| actor_user_id | UUID | Yes | FK → users.id |
| action | VARCHAR(100) | No | Action performed |
| entity_type | VARCHAR(100) | No | Affected entity type |
| entity_id | UUID | Yes | Affected entity identifier |
| before_data | JSONB | Yes | Previous state |
| after_data | JSONB | Yes | New state |
| request_id | VARCHAR(100) | Yes | Request correlation ID |
| ip_address | INET | Yes | Origin IP |
| user_agent | TEXT | Yes | Client information |
| created_at | TIMESTAMPTZ | No | Event timestamp |

Indexes:
- INDEX(organization_id, created_at)
- INDEX(actor_user_id, created_at)
- INDEX(entity_type, entity_id)
- INDEX(request_id)

Audit events must be append-only.

---

## 15. Cross-Entity Integrity Rules

The following rules require special attention because ordinary foreign keys do not enforce all the required business relationships.

### 15.1 Organization Ownership

A foreign key must not allow a record belonging to one organization to reference a parent record belonging to another organization.

Examples:

- An accounting entry must reference an accounting period belonging to the same organization.
- An electronic document must belong to the organization that imported it.
- A financial model must reference variables accessible within its organization.
- A cash flow run must use categories and accounts belonging to its organization.

These constraints may require composite foreign keys, database triggers, or application-level validation.

### 15.2 Accounting Entry Validation

Before posting:

- At least two journal entry lines must exist.
- Every line must reference an active account in the appropriate chart.
- Debits and credits must balance.
- The accounting period must be open.
- The posting operation must execute atomically.

### 15.3 Model Execution Validation

Before execution:

- The selected scenario must belong to the selected model version.
- Every node must reference a valid object.
- All dependencies must belong to the same model version.
- The dependency graph must be acyclic.
- Inputs must satisfy data type, unit, and temporal compatibility.

### 15.4 Historical Reproducibility

A calculation must preserve enough information to reproduce its result.

This includes:

- Model version.
- Scenario.
- Formula versions.
- Input values or input snapshots.
- Execution timestamp.
- Execution status.
- Relevant execution metadata.

---

## 16. Database Indexing Strategy

Indexes should support the most frequent access patterns.

Priority indexes:

1. Organization-scoped queries.
2. Membership and permission lookup.
3. Electronic document searches by CUFE, CUDE, number, and issue date.
4. Accounting queries by organization, period, account, and date.
5. Financial model version and execution lookup.
6. Variable values by variable and period.
7. Audit events by organization, actor, and timestamp.

Indexes must be validated against real query patterns and execution plans.

Avoid creating indexes on every column without a demonstrated access requirement.

---

## 17. Implementation Notes

The following implementation conventions are recommended:

- SQLAlchemy 2.x declarative mappings.
- UUID primary keys.
- PostgreSQL-specific constraints where necessary.
- Alembic for schema migrations.
- Pydantic schemas for API validation.
- Explicit database transactions for accounting posting.
- Application enums for controlled status and classification values.
- Separate domain services for accounting, document processing, and financial calculations.

The database must remain the authoritative persistence layer for business records.

---

## 18. Pending Technical Decisions

Before database implementation, the following points must be resolved:

1. Whether roles are globally defined, organization-specific, or support both through separate role scopes.
2. Whether an organization may have multiple active subscriptions.
3. Exact accounting framework and chart-of-accounts configuration.
4. Normalization of third parties across documents and accounting.
5. Exact uniqueness strategy for electronic documents.
6. Currency precision and rounding rules.
7. Variable value versioning and temporal granularity.
8. Snapshot structure for reproducible model executions.
9. Composite foreign keys and database-level tenant isolation.
10. Data retention and archival policies.

These decisions must be reflected in the corresponding Architecture Decision Records before finalizing the database schema.

---

**End of Document**