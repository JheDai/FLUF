# FLUFF — Functional Architecture

**Version:** 1.0.0  
**Status:** Draft  
**Project:** FLUFF  
**Related document:** General Architecture

---

## 1. Purpose

This document defines the functional architecture of FLUFF.

It describes the platform's functional modules, their responsibilities, business capabilities, interactions, information ownership and operational workflows.

It establishes the functional boundaries required for the design of the database, backend services and frontend applications.

## 2. Functional Overview

FLUFF is an accounting and financial management platform that transforms business information into structured accounting records and financial intelligence.

The platform is organized into functional modules covering:

1. Identity and access management.
2. Organization management.
3. Electronic document acquisition.
4. DIAN integration.
5. Accounting management.
6. Financial statement generation.
7. Financial modeling.
8. Variable management.
9. Formula evaluation.
10. Dependency management.
11. Visual model connections.
12. Cash flow analysis.
13. Analytics and dashboards.
14. Subscription management.
15. Audit and traceability.

Each module has a defined responsibility and must communicate with other modules through explicit contracts.

## 3. Functional Architecture Principles

The functional architecture follows these principles:

- Single responsibility per module.
- Explicit ownership of business information.
- Separation between accounting records and financial projections.
- Traceability from source documents to accounting records.
- Organization-level authorization.
- Reusable financial variables.
- Centralized formula evaluation.
- Controlled dependency execution.
- Consistent financial calculations.
- Independent validation of business operations.

## 4. Identity and Access Management

### 4.1 Purpose

Manage user identities, authentication and authorization.

### 4.2 Responsibilities

- User registration.
- User authentication.
- Session management.
- Password management.
- Role assignment.
- Permission validation.
- Access revocation.
- User account status management.

### 4.3 Main entities

- users
- roles
- permissions
- role_permissions
- organization_members

### 4.4 Business rules

- Each user represents an individual person.
- A user may access multiple organizations.
- Memberships define access within each organization.
- Permissions must be evaluated in the context of the active organization.
- Revoking membership must not delete historical business records.

## 5. Organization Management

### 5.1 Purpose

Manage organizations registered on FLUFF and their operational workspaces.

### 5.2 Responsibilities

- Organization registration.
- Organization profile management.
- Organization type management.
- Organization membership administration.
- Organization-specific settings.
- Organization status management.
- Workspace configuration.

### 5.3 Main entities

- organizations
- organization_members

### 5.4 Business rules

- Each organization has an independent workspace.
- Organizations own their accounting and financial records.
- Users access organizations through explicit authorization.
- Accounting firms are independent organizations.
- An accounting firm may have users authorized to access client organizations.
- Access to one organization does not grant access to another.

## 6. Data Acquisition Module

### 6.1 Purpose

Acquire external business information and make it available for internal processing.

### 6.2 Responsibilities

- External data acquisition.
- Import orchestration.
- Source identification.
- Document reception.
- Duplicate detection.
- Import status management.
- Processing coordination.
- Error handling.

### 6.3 Main entities

- import_jobs
- source_documents
- external_connections
- import_errors

These are conceptual entities. Their final structure will be established in the data model.

### 6.4 Business rules

- Every acquired document must have an identifiable source.
- Imported information must preserve its original representation when applicable.
- Duplicate documents must be detected.
- Failed imports must remain traceable.
- Acquired documents must be associated with the appropriate organization.

## 7. DIAN Integration Module

### 7.1 Purpose

Communicate with DIAN services to acquire and process electronic invoicing information.

### 7.2 Responsibilities

- DIAN service communication.
- SOAP request management where applicable.
- Authentication and credential handling.
- Electronic document retrieval.
- XML reception.
- UBL document parsing.
- Document validation.
- DIAN response interpretation.
- Integration error management.

### 7.3 Main entities

- dian_connections
- dian_requests
- electronic_documents
- document_validation_results

### 7.4 Business rules

- External service communication must be isolated from accounting logic.
- Original XML documents must be preserved.
- XML parsing must not automatically generate accounting entries.
- Documents must pass the required validations before entering subsequent processing stages.
- DIAN credentials must be protected.
- Every integration request must be traceable.

### 7.5 Processing stages

1. Establish the external connection.
2. Authenticate when required.
3. Submit the appropriate request.
4. Receive the response.
5. Preserve the original response.
6. Extract and validate document information.
7. Normalize the document.
8. Make the document available to the accounting workflow.

The specific services, request formats and capabilities must be validated against the applicable DIAN technical documentation.

## 8. Electronic Document Processing

### 8.1 Purpose

Convert electronic documents into structured business information.

### 8.2 Responsibilities

- XML parsing.
- UBL structure interpretation.
- Supplier identification.
- Customer identification.
- Invoice detail extraction.
- Tax information extraction.
- Currency and amount validation.
- Document classification.
- Document normalization.

### 8.3 Main entities

- electronic_documents
- document_parties
- document_lines
- document_taxes
- document_validation_results

### 8.4 Business rules

- The original document must remain available.
- Normalized information must retain its source references.
- Document identification must prevent duplicate processing.
- Extraction errors must be recorded.
- A document must not automatically become an accounting transaction.

## 9. Accounting Core

### 9.1 Purpose

Manage the organization's accounting information through double-entry bookkeeping.

### 9.2 Responsibilities

- Chart of accounts management.
- Accounting period management.
- Journal entry creation.
- Journal entry validation.
- Journal entry posting.
- Account movements.
- General ledger.
- Subsidiary ledgers.
- Trial balance.
- Accounting adjustments.
- Reversal entries.

### 9.3 Main entities

- chart_of_accounts
- accounts
- accounting_periods
- journal_entries
- journal_entry_lines
- accounting_documents
- accounting_adjustments

### 9.4 Business rules

- Every posted journal entry must satisfy debit-credit equality.
- Every accounting entry must belong to an organization.
- Posted accounting records must not be silently modified.
- Corrections must follow controlled adjustment or reversal procedures.
- Accounting accounts must be referenced through internal identifiers.
- Accounting entries must preserve their source references.
- Accounting periods must control posting eligibility.
- A commercial invoice is not equivalent to a cash movement.

### 9.5 Accounting workflow

1. Receive a validated business document or accounting operation.
2. Determine its accounting treatment.
3. Identify the relevant accounts.
4. Generate the proposed journal entry.
5. Validate accounting rules.
6. Submit for confirmation when required.
7. Post the entry.
8. Update account movements and balances.
9. Preserve the audit trail.

## 10. Financial Statement Engine

### 10.1 Purpose

Generate financial statements using accounting information.

### 10.2 Responsibilities

- Financial statement configuration.
- Statement templates.
- Account-to-rubric mapping.
- Balance calculation.
- Period-based aggregation.
- Comparative statements.
- Financial report generation.

### 10.3 Main entities

- financial_statement_templates
- financial_statement_sections
- financial_statement_items
- account_mappings
- financial_statement_results

### 10.4 Business rules

- Financial statements must use validated accounting information.
- Statement structures must support configurable rubrics.
- Account mappings must be traceable.
- Historical reports must preserve their reporting parameters.
- Stock values and flow values must be treated differently.
- Comparative periods must use consistent accounting criteria.

### 10.5 Initial statements

- Statement of Financial Position.
- Income Statement.
- Cash Flow Statement.
- Statement of Changes in Equity.

The exact accounting and regulatory presentation rules must be configurable according to the applicable reporting framework.

## 11. Financial Modeling Engine

### 11.1 Purpose

Create, manage and execute financial models for planning, forecasting and financial analysis.

### 11.2 Responsibilities

- Financial model creation.
- Model configuration.
- Model version management.
- Scenario management.
- Model execution.
- Projection generation.
- Historical data consumption.
- Forecast comparison.
- Result storage.

### 11.3 Main entities

- financial_models
- model_versions
- financial_scenarios
- model_executions
- model_results

### 11.4 Business rules

- Financial models must be independent of posted accounting records.
- Models may consume historical accounting information.
- Models may reference variables from other models when authorized.
- Model executions must preserve their input versions and parameters.
- Scenario results must be distinguishable from actual accounting information.
- Recalculation must not modify historical accounting entries.

## 12. Variable Manager

### 12.1 Purpose

Manage financial variables used throughout FLUFF.

### 12.2 Responsibilities

- Variable creation.
- Variable identification.
- Variable typing.
- Unit management.
- Variable classification.
- Variable provenance.
- Variable value management.
- Variable versioning.
- Variable sharing between models.
- Historical value management.

### 12.3 Main entities

- variables
- variable_values
- variable_sources
- variable_versions

### 12.4 Variable classifications

Variables must support the following natures:

- Stock.
- Flow.
- Rate.
- Quantity.
- Date.

Variables must also support different origins:

- Manual.
- Calculated.
- Extracted from source information.

### 12.5 Business rules

- Variables must have explicit data types.
- Units must be defined where applicable.
- Variable provenance must be traceable.
- Historical values must not be silently overwritten.
- Variables shared between models must respect organization-level authorization.
- Temporal characteristics must be defined according to the variable's meaning.

## 13. Formula Engine

### 13.1 Purpose

Evaluate formulas and perform controlled financial calculations.

### 13.2 Responsibilities

- Formula definition.
- Formula validation.
- Formula parsing.
- Variable reference resolution.
- Type compatibility validation.
- Unit compatibility validation.
- Formula execution.
- Error reporting.
- Calculation result generation.

### 13.3 Main entities

- formulas
- formula_versions
- formula_executions
- formula_results

### 13.4 Business rules

- Formula evaluation must use a controlled expression engine.
- Arbitrary code execution is prohibited.
- Formula inputs must be validated.
- Invalid units or incompatible data types must generate validation errors.
- Calculation results must preserve their input references.
- Formula versions must remain identifiable.

## 14. Dependency Engine

### 14.1 Purpose

Manage dependencies between financial models, variables and formulas.

### 14.2 Responsibilities

- Dependency registration.
- Dependency validation.
- Dependency graph construction.
- Cycle detection.
- Execution ordering.
- Dependency resolution.
- Recalculation coordination.
- Dependency error management.

### 14.3 Main entities

- model_dependencies
- dependency_executions

### 14.4 Business rules

- Dependencies must be represented as a Directed Acyclic Graph (DAG).
- Cyclic dependencies must be rejected in the initial execution architecture.
- Dependencies must respect organization-level authorization.
- Execution must follow a valid topological order.
- Dependency failures must be traceable.
- Changes to upstream variables must allow affected downstream calculations to be identified.

## 15. Model Connections Module

### 15.1 Purpose

Provide a visual interface for defining and understanding connections between financial models.

### 15.2 Responsibilities

- Canvas creation.
- Model node representation.
- Variable node representation.
- Connection creation.
- Connection validation feedback.
- Visual dependency management.
- Graph navigation.
- Model relationship visualization.

### 15.3 Technology

React Flow.

### 15.4 Business rules

- The canvas represents the dependency structure.
- The backend remains authoritative for dependency validation.
- Visual connections must correspond to valid backend relationships.
- Invalid connections must be rejected or clearly marked.
- Visual configuration must be separated from financial calculation logic.

## 16. Cash Flow Engine

### 16.1 Purpose

Calculate and analyze cash movements and projected liquidity.

### 16.2 Responsibilities

- Cash flow classification.
- Operating cash flow analysis.
- Investing cash flow analysis.
- Financing cash flow analysis.
- Cash flow projections.
- Liquidity analysis.
- Cash flow scenario comparison.

### 16.3 Main entities

- cash_flow_categories
- cash_flow_items
- cash_flow_results

### 16.4 Business rules

- Cash movements must be distinguished from accounting accruals.
- Cash flow reports must identify their underlying sources.
- Historical cash flow and projected cash flow must remain distinguishable.
- Cash flow projections may consume financial model variables.
- The engine must not interpret every accounting revenue or expense as an immediate cash movement.

## 17. Analytics and Dashboard Engine

### 17.1 Purpose

Present accounting and financial information through interactive dashboards and analytical reports.

### 17.2 Responsibilities

- Financial indicators.
- Accounting summaries.
- Performance metrics.
- Financial ratios.
- Trend analysis.
- Comparative analysis.
- Dashboard configuration.
- Visualization data preparation.

### 17.3 Main entities

- dashboards
- dashboard_widgets
- financial_indicators
- analytical_results

### 17.4 Business rules

- Analytical results must identify their source information.
- Historical and projected values must be distinguishable.
- Dashboards must respect organization permissions.
- Financial indicators must use documented calculation definitions.
- Visualization logic must not replace authoritative accounting calculations.

## 18. Subscription Management

### 18.1 Purpose

Manage commercial subscriptions and platform entitlements.

### 18.2 Responsibilities

- Plan management.
- Subscription creation.
- Subscription status.
- Subscription renewal.
- Feature entitlements.
- Usage limits.
- Subscription history.

### 18.3 Main entities

- plans
- subscriptions
- subscription_features
- organization_usage

### 18.4 Business rules

- Subscriptions belong to the contracting organization.
- Companies and accounting firms may subscribe independently.
- Subscription ownership does not determine ownership of client accounting information.
- Feature availability must be evaluated independently from user authorization.

## 19. Audit and Traceability

### 19.1 Purpose

Maintain a reliable history of relevant operations throughout FLUFF.

### 19.2 Responsibilities

- User action registration.
- Organization context registration.
- Accounting modification history.
- Document processing history.
- Financial model execution history.
- Access and permission change history.
- Relevant operation timestamps.

### 19.3 Main entities

- audit_logs
- audit_events

### 19.4 Business rules

- Relevant operations must identify the responsible user.
- Operations must identify the active organization.
- Accounting changes must remain traceable.
- Access revocation must preserve historical records.
- Audit information must not be silently altered through normal application workflows.

## 20. Main Functional Workflows

### 20.1 Electronic Invoice to Accounting

1. Acquire the electronic document.
2. Preserve the original XML.
3. Parse and validate its structure.
4. Normalize document information.
5. Identify the organization and document parties.
6. Classify the accounting operation.
7. Generate the proposed accounting entry.
8. Validate debit-credit equality.
9. Confirm and post the entry.
10. Make the accounting information available to financial reporting.

### 20.2 Accounting to Financial Statements

1. Retrieve posted accounting entries.
2. Retrieve the relevant account mappings.
3. Apply the statement template.
4. Calculate balances and period movements.
5. Generate the financial statement.
6. Preserve the reporting parameters and result.

### 20.3 Financial Model Execution

1. Select the financial model version.
2. Resolve input variables.
3. Identify upstream dependencies.
4. Validate the dependency graph.
5. Determine execution order.
6. Evaluate formulas.
7. Generate model results.
8. Store execution metadata.
9. Make results available to downstream models and dashboards.

### 20.4 Organization Access

1. An organization registers on FLUFF.
2. An administrator authorizes an individual user.
3. The system creates or activates the membership.
4. The organization assigns the applicable role.
5. The user accesses the organization according to the assigned permissions.
6. The organization may modify or revoke access.
7. Historical operations remain traceable.

## 21. Module Communication Principles

Modules must communicate through explicit service interfaces and documented contracts.

The following rules apply:

- Modules must not modify another module's internal data directly.
- Cross-module operations must use defined application services.
- Shared transactions must have explicit ownership.
- Events may be used for asynchronous operations.
- External integrations must use dedicated adapters.
- Module dependencies must be documented.
- Business rules must have a single authoritative implementation.

## 22. Functional Separation of Financial Information

FLUFF must distinguish three categories of financial information:

### Actual

Information derived from confirmed accounting records and other validated historical sources.

### Budgeted

Information representing approved financial plans or budgets.

### Projected

Information generated through financial models and assumptions.

These categories must remain distinguishable throughout calculations, reporting and analytics.

## 23. Related Architecture Documents

- General Architecture.
- Entity Relationship Model.
- Data Dictionary.
- Relationship and Cardinality Matrix.
- Security and Multi-Tenancy Architecture.
- Module Communication Contracts.
- Technical Implementation Roadmap.
- Architecture Decision Records.

---

**End of document.**