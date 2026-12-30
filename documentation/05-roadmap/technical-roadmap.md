# Document 08 — Technical Roadmap

**Project:** FLUFF  
**Document:** Technical Roadmap  
**Version:** 1.0.0  
**Status:** Proposed  
**Document Type:** Technical Planning and Implementation Sequence  
**Last Updated:** December 2026

---

## 1. Purpose

This document defines the technical implementation roadmap for FLUFF.

Its purpose is to establish a controlled implementation sequence that translates the approved functional architecture, data model, security model, and module communication contracts into a complete, production-grade software platform.

The roadmap identifies:

- Implementation phases and their dependencies.
- Technical objectives for each phase.
- Expected deliverables.
- Acceptance criteria and completion gates.
- Cross-cutting engineering requirements.
- Integration and infrastructure dependencies.
- Technical risks and architectural decision points.

This roadmap describes the intended development of the complete FLUFF platform. Phases are implementation boundaries, not restrictions on the final product scope.

## 2. Roadmap Principles

Implementation must follow these principles.

### 2.1 Architecture before feature accumulation

Modules must be implemented according to their approved responsibilities and communication contracts. Features must not introduce uncontrolled dependencies between modules.

### 2.2 Dependency-driven implementation

Foundational capabilities must be completed before dependent modules are implemented.

For example:

- Accounting requires identity, organization context, database integrity, and audit foundations.
- Financial statements require reliable accounting data.
- Financial modeling requires variables, formulas, dependency management, and versioned inputs.
- The visual modeling canvas requires an established backend graph and execution contract.

### 2.3 Data integrity is mandatory

Financial and accounting information must preserve its historical meaning.

The implementation must support:

- Immutable posted accounting entries.
- Reversal entries instead of silent modification or deletion.
- Referential integrity.
- Tenant isolation.
- Idempotent processing.
- Auditable operations.
- Traceable financial calculations.
- Reproducible model executions.

### 2.4 Modular monolith

FLUFF will initially be implemented as a modular monolith.

Modules will share one deployable backend application while maintaining explicit boundaries, ownership of business rules, and controlled communication.

Microservices are not part of the initial implementation strategy. Any future extraction must be justified by an Architecture Decision Record.

### 2.5 Security from the beginning

Authentication, authorization, organization context, tenant isolation, credential protection, and auditability must be incorporated into the foundations of the system.

They must not be postponed until the platform is already populated with business data.

### 2.6 Testable implementation

Each phase must include automated tests and explicit acceptance criteria. A module is not complete merely because its endpoints or screens work under manual testing.

### 2.7 No arbitrary delivery dates

Implementation order is determined by dependencies, technical readiness, and acceptance criteria. Calendar estimates must be established only after the scope and complexity of the relevant work are understood.

---

## 3. Architectural Baseline

The implementation must remain consistent with the architecture established in the preceding documents.

### 3.1 Technology stack

| Layer | Selected technology |
|---|---|
| Frontend | React |
| Frontend language | TypeScript |
| Styling | Tailwind CSS |
| Backend | Python |
| API framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Data validation | Pydantic |
| Configuration | Pydantic Settings |
| Database migrations | Alembic |
| XML processing | lxml |
| Modeling canvas | React Flow |
| Charts and analytics | Apache ECharts |
| Data tables | TanStack Table |
| Background jobs | Celery |
| Message broker / job infrastructure | Redis |
| Object storage | S3-compatible storage |
| Containerization | Docker |

The use of Celery, Redis, object storage, and Docker in production infrastructure must be introduced in the phases where their operational requirements become clear. Their future use must not create unnecessary dependencies in the foundational domain model.

### 3.2 Backend architectural structure

The backend must preserve the modular organization of the platform.

The exact package structure can evolve during implementation, but it must support:

- API interfaces.
- Application services and use cases.
- Domain entities and business rules.
- Infrastructure adapters.
- Persistence and repositories.
- Explicit module contracts.
- Centralized configuration and security.
- Automated tests.

A module must not directly manipulate another module's internal persistence structures merely because they share the same database.

### 3.3 Initial application modules

The implementation must account for the following business capabilities:

1. Identity and Access Management.
2. Organization Management.
3. Data Acquisition and DIAN Integration.
4. Electronic Document Processing.
5. Accounting Core.
6. Financial Statement Engine.
7. Financial Modeling Engine.
8. Variable Manager.
9. Formula Engine.
10. Dependency Engine.
11. Model Connections Canvas.
12. Cash Flow Engine.
13. Analytics and Dashboard Engine.
14. Subscription Management.
15. Audit and Traceability.

The implementation may group closely related technical packages, but must preserve the approved functional responsibilities and contracts.

---

## 4. Current Implementation Baseline

The roadmap begins from the following known project state:

- A GitHub repository exists for FLUFF.
- A backend foundation using FastAPI and PostgreSQL has been started.
- Initial architecture and data-model documentation has been developed.
- The project has an established modular-monolith direction.
- The technology stack and principal business modules have been selected.

The existence of a working backend foundation does not imply that all production engineering capabilities are already implemented.

The following items must be verified in the repository before they are treated as completed:

- Dependency and package management.
- Environment-specific configuration.
- Database connection lifecycle.
- SQLAlchemy model conventions.
- Alembic configuration and migration history.
- Automated test execution.
- Linting and formatting.
- Static type checking.
- Logging and error handling.
- Docker and deployment configuration.
- Continuous integration.

The roadmap must reflect actual repository evidence rather than assume that these capabilities already exist.

---

## 5. Implementation Phases

The phases below define the recommended implementation order. Some workstreams may overlap once their prerequisites and interfaces are stable.

### Phase 0 — Repository and Engineering Foundations

**Objective**

Establish a reproducible development environment and a maintainable engineering baseline.

**Dependencies**

Existing repository and initial backend foundation.

**Scope**

1. Inspect the existing repository and document its actual state.
2. Standardize Python dependency management.
3. Establish the backend package structure.
4. Configure environment variables and application settings.
5. Separate development, testing, staging, and production configuration.
6. Establish centralized logging.
7. Define exception handling and API response conventions.
8. Configure code formatting and linting.
9. Configure static type checking.
10. Establish automated test execution.
11. Define Git branching, pull request, and review conventions.
12. Establish a consistent approach to secrets and sensitive configuration.
13. Document local development and startup procedures.

**Deliverables**

- Reproducible backend development environment.
- Standardized dependency configuration.
- Application configuration module.
- Logging and exception-handling foundations.
- Test framework and initial tests.
- Code quality configuration.
- Repository contribution and development instructions.

**Acceptance criteria**

- A developer can configure and start the backend using documented instructions.
- Secrets are not committed to the repository.
- Environment configuration is validated at application startup.
- Tests can be executed consistently.
- Formatting, linting, and type-checking commands are documented and executable.
- The application reports configuration and infrastructure errors clearly.
- Existing functionality is preserved or intentionally migrated.

**Completion gate**

The repository has a stable, repeatable engineering workflow.

---

### Phase 1 — Database and Persistence Foundation

**Objective**

Establish the database architecture required by all business modules.

**Dependencies**

Phase 0.

**Scope**

1. Configure SQLAlchemy.
2. Configure Alembic.
3. Define database naming conventions.
4. Establish UUID primary key conventions.
5. Define timestamp and timezone conventions.
6. Define monetary and quantitative precision standards.
7. Establish foreign key and unique constraint conventions.
8. Define indexes based on expected access patterns.
9. Define transaction boundaries.
10. Establish repository and persistence patterns.
11. Implement migration management.
12. Establish database initialization and controlled reference-data seeding.
13. Define tenant-aware relational integrity patterns.
14. Establish database backup and restoration procedures.

**Data conventions**

- Use `NUMERIC` for monetary and other precision-sensitive financial values.
- Use timezone-aware timestamps for operational events.
- Use UUID identifiers consistently where defined by the data model.
- Enforce relationships through database constraints.
- Avoid floating-point arithmetic for accounting amounts.
- Define explicit precision, scale, rounding, and currency rules.
- Use composite foreign keys where necessary to prevent cross-organization references.
- Avoid relying exclusively on application-level checks for critical integrity rules.

**Deliverables**

- SQLAlchemy persistence foundation.
- Alembic configuration.
- Initial database migrations.
- Database naming and type conventions.
- Tenant-aware integrity patterns.
- Database initialization and seed procedures.
- Backup and restoration documentation.

**Acceptance criteria**

- A clean database can be created from migrations.
- Existing migrations can be applied in a controlled sequence.
- Foreign key and uniqueness constraints work as intended.
- Tenant-aware relationships cannot silently reference records belonging to another organization.
- Monetary values retain the required precision.
- Database transaction behavior is tested.
- A backup can be restored into a separate environment.

**Completion gate**

The database is a reliable foundation for the business modules.

---

### Phase 2 — Identity, Organization and Authorization

**Objective**

Implement user identity, organization ownership, membership, and access control.

**Dependencies**

Phases 0 and 1.

**Scope**

1. User registration and identity lifecycle.
2. Authentication.
3. Session and token lifecycle.
4. Password hashing and credential protection.
5. Organization creation and management.
6. Organization types, including `company` and `accounting_firm`.
7. Organization membership.
8. User invitations and membership activation.
9. Roles and permissions.
10. Organization-specific authorization.
11. Organization context resolution.
12. Membership revocation.
13. Authorization enforcement in API and application services.
14. Security event logging.

**Approved organization access model**

An organization owns its information and controls which users can access it.

A company may authorize individual user accounts to access its information and assign permissions to those users.

A user may belong to multiple organizations and have different permissions in each one.

An accounting firm may have its own organization and users. When an accountant needs access to a client company's information, the client company grants access to that accountant's individual user account.

No special intermediary firm-client relationship is required to represent this access.

The implementation must not introduce an `accounting_engagements` entity to model this arrangement.

**Security requirements**

- Every organization-scoped operation must resolve an authorized organization context.
- Authorization must be evaluated for the active organization.
- A user's membership in one organization must not imply access to another.
- Revoking access must not delete the organization's records or historical activity.
- Administrative permissions must be explicit.
- Sensitive operations must be auditable.

**Deliverables**

- Identity and authentication services.
- Organization management services.
- Membership model and lifecycle.
- Roles and permissions.
- Organization context resolution.
- Authorization dependencies and policies.
- Security tests.

**Acceptance criteria**

- Users can authenticate and manage their sessions.
- Users can belong to multiple organizations.
- An organization can grant and revoke access to individual users.
- Permissions are enforced independently for each organization.
- Unauthorized cross-tenant access is rejected.
- Revocation immediately prevents new unauthorized operations.
- Historical data remains intact after membership revocation.
- Tests cover access boundaries and privilege escalation attempts.

**Completion gate**

All organization-scoped application operations can rely on a verified identity and authorization context.

---

### Phase 3 — Subscription Management

**Objective**

Implement the commercial access and subscription capabilities.

**Dependencies**

Phases 1 and 2.

**Scope**

1. Subscription plans.
2. Plan features and entitlements.
3. Organization subscriptions.
4. Subscription lifecycle and status.
5. Billing periods.
6. Plan changes.
7. Renewal and expiration.
8. Payment integration boundaries.
9. Subscription history.
10. Feature entitlement enforcement.

**Approved commercial rule**

Subscriptions belong to organizations.

An accounting firm's subscription does not automatically cover the companies to which its users have been granted access.

Each organization manages its own subscription and entitlements independently.

**Deliverables**

- Subscription domain model.
- Plan and feature definitions.
- Organization subscription lifecycle.
- Entitlement evaluation service.
- Subscription audit history.
- Payment integration contracts.

**Acceptance criteria**

- Each organization has an independently evaluated subscription.
- Subscription status is enforced consistently.
- Entitlements are evaluated through a centralized application service.
- Changes in subscription status are auditable.
- Access to a client's organization is not treated as coverage by the accounting firm's subscription.

**Completion gate**

Commercial rules can be enforced without duplicating subscription logic across modules.

---

### Phase 4 — Audit and Traceability Foundation

**Objective**

Establish a consistent record of significant business and system operations.

**Dependencies**

Phases 1 and 2. Subscription-related audit events are integrated as Phase 3 becomes available.

**Scope**

1. Audit event structure.
2. Actor identification.
3. Organization identification.
4. Correlation and causation identifiers.
5. Event timestamps.
6. Resource identification.
7. Operation classification.
8. Before-and-after information where appropriate.
9. Sensitive-data redaction.
10. Audit retrieval and authorization.
11. Integration with module communication contracts.

**Requirements**

Audit records must not be treated as ordinary mutable business data.

The audit mechanism must preserve the origin and context of important operations without unnecessarily duplicating sensitive information.

At minimum, significant events must support:

- Actor.
- Organization.
- Operation.
- Affected resource.
- Timestamp.
- Correlation identifier.
- Origin or execution context.

**Deliverables**

- Audit event model.
- Audit application service.
- Audit persistence.
- Audit integration contracts.
- Audit access policies.

**Acceptance criteria**

- Critical operations generate audit records.
- Audit records identify the actor and organization.
- Audit information is protected against unauthorized modification.
- Sensitive information is not unnecessarily exposed in audit payloads.
- Audit records can be retrieved only by authorized users.

**Completion gate**

Business modules can produce consistent, organization-scoped audit evidence.

---

### Phase 5 — DIAN Integration and Data Acquisition

**Objective**

Establish the infrastructure for acquiring electronic documents and information through authorized DIAN services.

**Dependencies**

Phases 0, 1, 2, and 4.

**Scope**

1. DIAN integration architecture.
2. SOAP communication infrastructure.
3. Service configuration and endpoint management.
4. Authentication and credential handling.
5. Certificate and cryptographic material management where required.
6. Request and response serialization.
7. SOAP fault handling.
8. Connection and timeout management.
9. Retry policies.
10. Import job lifecycle.
11. External request traceability.
12. Raw response preservation where legally and technically appropriate.
13. Document acquisition status.
14. Integration monitoring.

**Technical approach**

The integration must isolate DIAN-specific communication from the accounting and document-processing domains.

SOAP clients, service adapters, credentials, endpoint configuration, and transport-level concerns belong in the integration boundary.

The rest of the platform must interact with normalized application contracts rather than depend directly on SOAP implementation details.

**DIAN specification requirement**

The implementation must be validated against the applicable official DIAN technical documentation at development time.

The supplied technical references include the *Guía Herramienta para el Consumo de Web Services* and the electronic invoicing technical annexes.

The exact service operations, endpoint URLs, request structures, authentication requirements, response schemas, certificate requirements, and testing procedures must be verified against the applicable documentation and DIAN environment.

This roadmap does not assume that a particular SOAP operation or endpoint is available without that verification.

The integration must distinguish between:

- DIAN service availability.
- Transport and authentication errors.
- SOAP faults.
- Business-level response statuses.
- Document validation outcomes.
- Successful acquisition and persistence.

**Deliverables**

- DIAN integration adapter.
- SOAP communication client.
- Credential and certificate handling strategy.
- Import and acquisition job model.
- Request/response traceability.
- Error classification and retry policies.
- Integration tests using supported test environments.

**Acceptance criteria**

- SOAP communication follows the applicable DIAN specifications.
- Credentials and certificates are not exposed in logs or API responses.
- Transport failures and business errors are distinguishable.
- Requests and results are traceable.
- Retry behavior does not create duplicate business records.
- Integration behavior is tested against the available DIAN testing environment.

**Completion gate**

FLUFF can acquire electronic-document information through a controlled, testable, and traceable integration boundary.

---

### Phase 6 — Electronic Document Processing

**Objective**

Convert acquired electronic documents into validated, normalized, traceable business records.

**Dependencies**

Phases 1, 2, 4, and 5.

**Scope**

1. Original XML preservation.
2. Document type identification.
3. UBL/XML parsing.
4. Namespace handling.
5. Schema and structural validation.
6. DIAN-specific validation rules.
7. Issuer and recipient identification.
8. Document numbering and identification.
9. Dates and currency.
10. Document totals.
11. Lines and item details.
12. Taxes and tax breakdowns.
13. Discounts and charges.
14. References to related documents.
15. Credit notes and debit notes.
16. Duplicate detection.
17. Normalized document persistence.
18. Processing status and error reporting.
19. Document retrieval and authorized access.

**Important design rules**

The original XML must be preserved independently of normalized database records.

The system must retain sufficient information to trace normalized values back to the source document.

A parsed document is not automatically an accounting entry.

Document processing must not silently create accounting movements without the explicit accounting workflow.

The document model must distinguish document validation, acquisition, processing, and accounting status.

**Deliverables**

- XML ingestion pipeline.
- Document parser.
- Validation services.
- Normalized electronic document model.
- Document line and tax models.
- Original XML storage integration.
- Duplicate detection.
- Processing status and error reporting.

**Acceptance criteria**

- Supported document types can be parsed and normalized.
- Original XML remains available and traceable.
- Invalid documents are identified with meaningful errors.
- Duplicate acquisition does not create duplicate normalized documents.
- Monetary totals and tax details preserve the source values and applicable precision.
- Documents remain isolated by organization.
- Credit notes and debit notes retain their relationships to referenced documents.
- Document processing does not automatically post accounting entries.

**Completion gate**

Electronic documents are available as validated business information for controlled downstream use.

---

### Phase 7 — Accounting Core

**Objective**

Implement the accounting engine as the authoritative source of posted accounting facts.

**Dependencies**

Phases 1, 2, 4, and 6.

**Scope**

1. Chart of accounts.
2. Account hierarchy.
3. Account classification and configuration.
4. Accounting periods.
5. Period opening and closing controls.
6. Journal entries.
7. Journal entry lines.
8. Debit and credit rules.
9. Accounting entry validation.
10. Posting workflow.
11. Reversal workflow.
12. Source-document references.
13. Accounting policies and configuration.
14. Period locks.
15. Accounting queries and balances.
16. Audit integration.

**Accounting invariants**

- Every posted entry must be balanced.
- Total debits must equal total credits.
- Posted entries cannot be silently edited or deleted.
- Corrections to posted entries must use reversal entries and, where appropriate, replacement entries.
- Source documents must be traceable.
- Accounting periods must enforce their status and closing rules.
- Account references must use persistent account identifiers, not manually typed account codes.
- A commercial document must not be confused with a cash movement or a complete accounting entry.

For example, a credit sale may recognize revenue and accounts receivable without an immediate cash inflow.

**Reversal design**

The accounting model must support the approved reversal relationship, including `journal_entries.reversed_entry_id` where defined in the data model.

The system must enforce the applicable reversal rules, including preventing invalid or repeated reversals where the accounting policy requires it.

**Deliverables**

- Chart of accounts services.
- Accounting period services.
- Journal entry and line models.
- Validation and posting services.
- Reversal services.
- Accounting queries.
- Source-document integration.
- Accounting audit trail.

**Acceptance criteria**

- Unbalanced entries cannot be posted.
- Posted entries cannot be modified or deleted through ordinary operations.
- Reversals preserve the original entry and establish a traceable relationship.
- Period closing rules are enforced.
- Account references are validated.
- Source documents can be traced to resulting accounting entries.
- Tests cover debit-credit equality, rounding, precision, period locks, reversal rules, and tenant isolation.

**Completion gate**

The Accounting Core reliably records and protects the organization's accounting facts.

---

### Phase 8 — Financial Statement Engine

**Objective**

Transform accounting information into structured financial statements.

**Dependencies**

Phases 1, 2, 4, and 7.

**Scope**

1. Financial statement definitions.
2. Statement templates.
3. Template versions.
4. Financial statement categories and line items.
5. Account-to-line mappings.
6. Mapping rules.
7. Period selection.
8. Balance and movement retrieval.
9. Stock and flow treatment.
10. Statement calculation.
11. Statement execution history.
12. Result snapshots.
13. Validation and reconciliation.
14. Presentation-ready output.

**Architectural separation**

The Financial Statement Engine interprets and presents accounting information.

It must not become a second accounting engine or modify posted accounting records.

Templates and mappings must be versioned so that historical statement results can be interpreted in the context of the rules used to generate them.

**Deliverables**

- Financial statement template model.
- Template versioning.
- Account mapping engine.
- Statement calculation services.
- Statement execution records.
- Reconciliation and validation services.

**Acceptance criteria**

- Statements can be generated from posted accounting information.
- Account mappings are explicit and versioned.
- Stock and flow concepts are handled correctly.
- Historical executions retain the relevant template and mapping versions.
- Statement results can be traced to their underlying accounting information.
- Financial statement generation does not modify accounting records.

**Completion gate**

FLUFF can generate reproducible financial statements from the Accounting Core.

---

### Phase 9 — Variable Manager

**Objective**

Create a unified system for managing the inputs and outputs used in financial calculations and models.

**Dependencies**

Phases 1, 2, and 4. Integration with accounting and financial statements begins after their contracts are available.

**Scope**

1. Variable definitions.
2. Variable identifiers and names.
3. Data types.
4. Units of measurement.
5. Variable nature.
6. Provenance.
7. Manual values.
8. Calculated values.
9. Values extracted from source data.
10. Time-series values.
11. Versioning.
12. Period and date associations.
13. Scenario associations.
14. Bindings to source modules.
15. Validation and authorization.

**Variable nature**

The variable system must distinguish at least:

- `stock`
- `flow`
- `rate`
- `quantity`
- `date`

Data type, unit, nature, provenance, and temporal interpretation are separate dimensions. They must not be collapsed into one classification.

Variables must support the distinction between actual, budgeted, and projected information where applicable.

A frequency field must not be mandatory for every variable. Temporal characteristics must be defined according to the variable's actual use.

**Deliverables**

- Variable definition model.
- Variable value model.
- Provenance and source references.
- Time-series support.
- Versioning.
- Validation services.
- Integration contracts for upstream and downstream modules.

**Acceptance criteria**

- Variables have explicit data types, units, and nature.
- Values preserve provenance.
- Historical values and versions remain traceable.
- Temporal behavior is explicit.
- Manual, calculated, and extracted values can be distinguished.
- Invalid values are rejected before they enter financial calculations.

**Completion gate**

The platform has a consistent and traceable representation of financial and operational variables.

---

### Phase 10 — Formula Engine

**Objective**

Implement a controlled calculation engine for financial formulas and derived variables.

**Dependencies**

Phase 9.

**Scope**

1. Formula representation.
2. Formula parsing.
3. Abstract syntax tree (AST).
4. Supported operators.
5. Supported functions.
6. Type validation.
7. Unit validation.
8. Temporal validation.
9. Formula versioning.
10. Calculation execution.
11. Error reporting.
12. Calculation traceability.

**Security and correctness**

Formula execution must not use unrestricted Python `eval` or arbitrary code execution.

The formula language must be explicitly defined and parsed into a controlled representation.

The engine must validate:

- Operand types.
- Result types.
- Unit compatibility.
- Variable nature.
- Temporal compatibility.
- Missing or invalid inputs.
- Division by zero and other mathematical exceptions.

**Deliverables**

- Formula language specification.
- Parser and AST.
- Formula validator.
- Calculation engine.
- Supported function library.
- Versioned formula definitions.
- Calculation tests.

**Acceptance criteria**

- Formulas are parsed into a controlled representation.
- Arbitrary code cannot be executed through formula input.
- Type and unit mismatches are detected.
- Calculation results are reproducible for the same inputs and formula version.
- Errors identify the relevant formula and input.
- Formula versions remain traceable.

**Completion gate**

FLUFF can safely calculate derived values through a controlled formula language.

---

### Phase 11 — Dependency Engine

**Objective**

Manage dependencies between variables, formulas, financial statements, and model components.

**Dependencies**

Phases 9 and 10.

**Scope**

1. Dependency representation.
2. Directed graph structure.
3. Dependency registration.
4. Graph validation.
5. Cycle detection.
6. Topological ordering.
7. Execution planning.
8. Dependency invalidation.
9. Execution traceability.
10. Dependency error reporting.

**Initial execution model**

The initial dependency engine must use a directed acyclic graph (DAG).

Cycles must be detected and rejected during validation.

Execution must follow a valid topological order so that dependencies are evaluated before their consumers.

The initial implementation must not silently introduce iterative calculations or cyclic dependencies.

**Future extension**

Advanced modeling may later require scenario-specific dependencies, sensitivity analysis, iterative calculations, dynamic dependencies, or incremental recomputation.

These capabilities must be introduced through explicit design decisions and validation rules rather than weakening the initial DAG guarantees.

**Deliverables**

- Dependency graph model.
- Graph validation service.
- Cycle detection.
- Topological execution planner.
- Dependency execution records.
- Automated graph tests.

**Acceptance criteria**

- Valid dependency graphs can be constructed.
- Cycles are detected and rejected.
- Execution order respects dependencies.
- Invalid graphs cannot be executed.
- Dependency failures are traceable.
- Graph behavior is deterministic for equivalent inputs.

**Completion gate**

The platform can validate and plan execution of interconnected financial calculations.

---

### Phase 12 — Financial Modeling Engine

**Objective**

Implement the engine for building, versioning, and executing financial models.

**Dependencies**

Phases 8, 9, 10, and 11.

**Scope**

1. Financial model definitions.
2. Model components.
3. Model versions.
4. Variable bindings.
5. Formula bindings.
6. Financial statement inputs.
7. Actual data.
8. Budgeted data.
9. Projected data.
10. Scenario definitions.
11. Model execution.
12. Execution snapshots.
13. Result persistence.
14. Calculation traceability.
15. Comparison between executions.
16. Model validation.

**Architectural rules**

The Financial Modeling Engine must consume accounting and financial statement information through explicit contracts.

Model execution must not modify actual accounting records.

Actual, budgeted, and projected values must remain distinguishable.

Every execution must retain sufficient information to explain its results, including:

- Model version.
- Formula versions.
- Input values or references.
- Relevant variable versions.
- Scenario context.
- Execution timestamp.
- Execution status.
- Result snapshot.
- Correlation and traceability information.

**Deliverables**

- Financial model domain.
- Model versioning.
- Scenario management.
- Variable and formula bindings.
- Execution orchestration.
- Result snapshots.
- Comparison and traceability services.

**Acceptance criteria**

- Models can be created and versioned.
- Model execution uses validated dependencies.
- Results are reproducible from retained execution inputs and versions.
- Actual accounting information remains unchanged.
- Actual, budgeted, and projected values are distinguishable.
- Failed executions preserve meaningful diagnostic information.
- Model results can be traced to their inputs and calculations.

**Completion gate**

FLUFF can execute versioned financial models with reproducible and traceable results.

---

### Phase 13 — Model Connections Canvas

**Objective**

Provide the visual interface for constructing and understanding relationships between model components.

**Dependencies**

Phases 10, 11, and 12.

**Scope**

1. React application foundation for the canvas.
2. React Flow integration.
3. Node types.
4. Edge types.
5. Node configuration.
6. Variable connections.
7. Formula connections.
8. Financial statement connections.
9. Model component configuration.
10. Graph validation feedback.
11. Model persistence.
12. Canvas loading and reconstruction.
13. Version-aware editing.
14. Execution status visualization.
15. Error and dependency visualization.

**Authority boundary**

The frontend canvas is a visual editor, not the authoritative calculation engine.

The backend remains responsible for:

- Graph validation.
- Dependency integrity.
- Cycle detection.
- Execution planning.
- Formula validation.
- Model execution.
- Persisted model versions.

The frontend must communicate through the approved backend contracts.

**Deliverables**

- React application foundation.
- Canvas workspace.
- Node and edge components.
- Model configuration interfaces.
- Backend graph integration.
- Validation feedback.
- Model persistence and reconstruction.

**Acceptance criteria**

- Users can construct and edit supported model graphs.
- Invalid connections are identified.
- The backend validates the submitted graph.
- Saved models can be reconstructed.
- Canvas state does not replace the authoritative backend model.
- Model versions and execution results are represented consistently.
- Users cannot bypass backend authorization through frontend interactions.

**Completion gate**

Users can visually build and inspect financial models through a controlled interface.

---

### Phase 14 — Cash Flow Engine

**Objective**

Implement cash flow analysis based on accounting facts and explicitly defined financial model inputs.

**Dependencies**

Phases 7, 8, 9, and 12.

**Scope**

1. Cash flow definitions.
2. Cash and cash-equivalent account mappings.
3. Operating activities.
4. Investing activities.
5. Financing activities.
6. Cash flow classifications.
7. Historical cash flow.
8. Projected cash flow.
9. Cash flow reconciliation.
10. Period comparisons.
11. Integration with financial models.
12. Execution and result traceability.

**Requirements**

Cash flow must be based on the actual economic and accounting nature of transactions.

An invoice must not be interpreted as an immediate cash receipt simply because it represents a sale.

Historical cash flow and projected cash flow must remain distinguishable.

The engine must support reconciliation with the relevant accounting balances and movements.

**Deliverables**

- Cash flow classification model.
- Cash flow calculation services.
- Historical cash flow reporting.
- Projected cash flow integration.
- Reconciliation services.

**Acceptance criteria**

- Cash flow classifications are explicit.
- Historical cash flow is derived from appropriate accounting information.
- Projected cash flow uses clearly identified model assumptions.
- Credit sales are not incorrectly treated as immediate cash receipts.
- Results can be reconciled and traced to their sources.

**Completion gate**

FLUFF can generate traceable historical and projected cash flow information.

---

### Phase 15 — Analytics and Dashboard Engine

**Objective**

Provide analytical views and interactive dashboards across the platform.

**Dependencies**

Phases 7, 8, 12, and 14.

**Scope**

1. Dashboard definitions.
2. Dashboard permissions.
3. Financial indicators.
4. KPI definitions.
5. Aggregated analytical queries.
6. Time-series data.
7. Period comparisons.
8. Scenario comparisons.
9. Chart configuration.
10. Data table integration.
11. Filters and drill-down.
12. Export capabilities.
13. Performance optimization.

**Frontend technologies**

- Apache ECharts for charting.
- TanStack Table for structured and interactive tables.

**Requirements**

Analytics must consume authorized data through defined application interfaces.

Dashboard calculations must not duplicate authoritative accounting or financial-modeling logic.

Each indicator must have a clear definition, source, period, and calculation context.

**Deliverables**

- Analytics query services.
- KPI definitions.
- Dashboard configuration.
- ECharts integration.
- TanStack Table integration.
- Drill-down and filtering.
- Dashboard authorization.

**Acceptance criteria**

- Dashboards display authorized organization data.
- Indicators have traceable definitions.
- Results can be reconciled with their authoritative sources.
- Filters and period selections behave consistently.
- Large queries are handled through appropriate pagination, aggregation, and optimization.
- Dashboard access respects organization permissions.

**Completion gate**

Users can analyze financial and operational information through consistent, traceable dashboards.

---

### Phase 16 — Frontend Application Integration

**Objective**

Complete the user-facing application and integrate all implemented backend capabilities into a coherent product experience.

**Dependencies**

Frontend foundation may begin during earlier phases. Full integration depends on stable API contracts and the corresponding backend modules.

**Scope**

1. Application shell and navigation.
2. Authentication and session management.
3. Organization selection and context.
4. User and membership management.
5. Permission-aware interfaces.
6. Subscription and entitlement interfaces.
7. Electronic document management.
8. Accounting workflows.
9. Financial statement interfaces.
10. Variable and formula management.
11. Financial model management.
12. Canvas integration.
13. Cash flow analysis.
14. Dashboards.
15. Audit history.
16. Error and notification handling.
17. Accessibility and responsive behavior.

**Requirements**

Frontend permissions are not a substitute for backend authorization.

The frontend must reflect the active organization context and must not assume that access to one organization grants access to another.

All critical workflows must use the corresponding backend application contracts.

**Deliverables**

- Integrated React application.
- Shared UI components.
- Authenticated navigation.
- Organization-aware workflows.
- Module interfaces.
- API integration layer.
- User-facing error handling.
- Responsive and accessible interfaces.

**Acceptance criteria**

- Users can navigate the platform according to their permissions.
- Organization context is visible and consistently applied.
- Backend authorization remains authoritative.
- Critical business workflows operate end to end.
- API errors are handled consistently.
- The interface does not expose unauthorized information.
- User workflows are validated through end-to-end tests.

**Completion gate**

The implemented backend capabilities are accessible through a consistent and secure application experience.

---

### Phase 17 — Background Processing and Production Infrastructure

**Objective**

Establish the operational infrastructure required for reliable production execution.

**Dependencies**

Phases 0, 1, 2, 4, and the background-processing requirements of the integrated modules.

**Scope**

1. Docker-based application packaging.
2. Production configuration.
3. Celery worker infrastructure.
4. Redis integration.
5. Background job lifecycle.
6. Job retries and failure handling.
7. Idempotent job execution.
8. Transactional Outbox where required.
9. Object storage integration.
10. Document retention and retrieval.
11. Structured logging.
12. Monitoring and alerting.
13. Health checks.
14. Database connection and resource management.
15. Backup automation.
16. Recovery procedures.
17. Deployment automation.

**Background job requirements**

Background jobs must not create inconsistent states when a worker fails or retries an operation.

Operations that may be retried must have explicit idempotency rules.

Where a database transaction must reliably publish an event or schedule downstream processing, the implementation must use the approved transactional communication strategy, including the Transactional Outbox where appropriate.

**Object storage requirements**

Original XML documents and other large files must be stored through a controlled storage abstraction.

The database should retain metadata, ownership, references, checksums, and relevant processing status rather than unnecessarily duplicating large binary content.

Storage access must respect organization authorization and retention policies.

**Deliverables**

- Containerized application.
- Background worker infrastructure.
- Job execution and retry mechanisms.
- Redis configuration.
- Object storage adapter.
- Observability foundation.
- Backup and recovery automation.
- Deployment procedures.

**Acceptance criteria**

- The application can be deployed in a controlled environment.
- Background jobs have observable states.
- Retries do not create duplicate business operations.
- Failed jobs can be diagnosed and recovered.
- Stored documents remain protected by organization access rules.
- Logs and metrics support operational diagnosis.
- Backup and restoration procedures are tested.
- Deployment and rollback procedures are documented.

**Completion gate**

The platform has the operational capabilities required for controlled production deployment.

---

### Phase 18 — Quality Assurance, Security and Production Readiness

**Objective**

Validate the complete platform before production release and establish continuous quality controls.

**Dependencies**

All production-critical modules and infrastructure.

**Scope**

1. Unit testing.
2. Integration testing.
3. Contract testing.
4. End-to-end testing.
5. Tenant-isolation testing.
6. Authorization testing.
7. Accounting invariant testing.
8. Financial calculation testing.
9. DIAN integration testing.
10. Background job reliability testing.
11. Performance and load testing.
12. Security testing.
13. Dependency vulnerability scanning.
14. Backup and recovery testing.
15. Data migration testing.
16. Operational readiness review.
17. Production acceptance.

**Testing strategy**

| Test type | Primary objective |
|---|---|
| Unit | Validate isolated business rules |
| Integration | Validate interaction with database and infrastructure |
| Contract | Validate module and API boundaries |
| End-to-end | Validate complete user workflows |
| Tenant isolation | Prevent cross-organization data access |
| Accounting invariants | Preserve double-entry and posting rules |
| Financial calculations | Validate formulas, units, and results |
| DIAN integration | Validate communication and document acquisition |
| Reliability | Validate retries, idempotency, and failure recovery |
| Performance | Validate response times and resource behavior |
| Security | Identify vulnerabilities and authorization weaknesses |

**Mandatory quality gates**

- No unresolved critical security vulnerabilities.
- No known cross-tenant access defects.
- Accounting invariants pass automated tests.
- Financial calculations have validated expected results.
- Critical workflows pass end-to-end tests.
- Database migrations are tested.
- Backup restoration is demonstrated.
- Monitoring and alerting are operational.
- Production configuration and secrets are reviewed.
- Operational procedures are documented.

**Completion gate**

The platform satisfies the technical, functional, security, and operational requirements for production release.

---

## 6. Cross-Cutting Engineering Requirements

The following requirements apply throughout all phases.

### 6.1 Multi-tenancy

Every organization-owned record must have an explicit ownership and authorization model.

The implementation must prevent:

- Cross-organization record access.
- Cross-organization relationship creation.
- Unauthorized queries.
- Unauthorized document retrieval.
- Unauthorized background processing.
- Data leakage through logs, exports, or analytics.

Tenant isolation must be enforced at application and persistence boundaries as appropriate.

### 6.2 Audit and traceability

Important business operations must produce traceable records.

The implementation must preserve actor, organization, resource, operation, timestamp, and correlation context.

Financial calculations must retain sufficient lineage to explain their results.

### 6.3 Idempotency

Any operation that may be repeated due to retries, external delivery behavior, or user resubmission must define its idempotency strategy.

This is particularly important for:

- Electronic document acquisition.
- Document processing.
- Accounting posting.
- Reversal workflows.
- Background jobs.
- Financial model execution.
- External service communication.

Idempotency must not be implemented by indiscriminately rejecting legitimate repeated business actions. The key and scope must reflect the business operation.

### 6.4 Versioning

Versioning must be applied where historical interpretation or reproducibility depends on the definition used at the time.

Relevant areas include:

- API and module contracts.
- Financial statement templates.
- Account mappings.
- Variables.
- Formulas.
- Financial models.
- Scenarios.
- Calculation executions.

### 6.5 Decimal and currency correctness

Financial calculations must use explicit precision and rounding rules.

The implementation must not use binary floating-point values as the authoritative representation of accounting amounts.

Currency must be explicit wherever monetary values are stored or exchanged.

### 6.6 Observability

Application operations must support structured logs and correlation identifiers.

The system must distinguish business errors, validation errors, authorization failures, infrastructure errors, and external integration failures.

Sensitive credentials, tokens, and unnecessary personal or financial data must not be exposed in logs.

### 6.7 API and contract governance

Modules must communicate through the mechanisms defined in Document 07.

New cross-module dependencies must be reviewed before implementation.

Changes to contracts must consider version compatibility and automated contract tests.

---

## 7. Dependency and Execution Overview

The following diagram summarizes the principal implementation dependencies.

```mermaid
flowchart TD
    A[Repository and Engineering Foundations] --> B[Database and Persistence]
    B --> C[Identity and Organization]
    C --> D[Subscription Management]
    C --> E[Audit and Traceability]

    B --> F[DIAN Integration]
    C --> F
    E --> F

    F --> G[Electronic Document Processing]
    G --> H[Accounting Core]
    B --> H
    C --> H
    E --> H

    H --> I[Financial Statement Engine]
    I --> J[Variable Manager]
    H --> J

    J --> K[Formula Engine]
    K --> L[Dependency Engine]
    L --> M[Financial Modeling Engine]

    M --> N[Model Connections Canvas]
    H --> O[Cash Flow Engine]
    M --> O

    I --> P[Analytics and Dashboards]
    M --> P
    O --> P

    C --> Q[Frontend Integration]
    N --> Q
    P --> Q

    A --> R[Production Infrastructure]
    B --> R
    E --> R
    R --> S[Quality Assurance and Production Readiness]
    Q --> S
```

The diagram represents principal dependencies, not an exhaustive execution graph. Some foundational frontend, infrastructure, testing, and operational work can proceed in parallel once the relevant contracts are stable.

---

## 8. Parallel Workstreams

Parallel implementation is permitted when module ownership and contracts are sufficiently stable.

Examples:

| Workstream | Can overlap with | Required condition |
|---|---|---|
| Frontend foundation | Backend foundations | API and UI conventions are documented |
| Subscription Management | IAM completion | Organization and membership contracts are stable |
| Audit integration | Business module development | Audit contract is established |
| DIAN adapter | Document-processing design | Acquisition and document contracts are defined |
| Financial statement templates | Accounting implementation | Accounting data contracts are stable |
| Variable Manager | Financial statement development | Variable domain is defined |
| Canvas interface foundation | Formula and dependency development | Node and graph contracts are agreed |
| Infrastructure automation | Module development | Deployment architecture is defined |
| Automated testing | All phases | Test conventions and environments are available |

Parallel work must not bypass architectural ownership or introduce duplicated business rules.

---

## 9. Architecture Decision Dependencies

The following decisions must be documented or confirmed through Architecture Decision Records when implementation requires a definitive choice.

| Decision area | Required consideration |
|---|---|
| Authentication | Token/session strategy, expiration, revocation, and recovery |
| Authorization | Role and permission granularity |
| Tenant isolation | Application controls, database constraints, and possible PostgreSQL row-level security |
| Database identifiers | UUID strategy and generation |
| Audit retention | Retention periods, immutability, and access |
| DIAN integration | Applicable services, environments, authentication, and certificate handling |
| XML storage | Storage provider, retention, encryption, and integrity verification |
| Accounting policies | Posting, closing, reversal, and precision rules |
| Financial statements | Template governance and versioning |
| Formula language | Supported syntax, functions, types, and units |
| Dependency execution | DAG execution and future advanced calculation requirements |
| Background jobs | Retry policy, concurrency, and failure handling |
| Financial model snapshots | Required input and execution retention |
| Deployment | Hosting, environments, secrets, and recovery strategy |

These decisions must be resolved when their dependent implementation requires them. The roadmap does not assume that every unresolved infrastructure or policy detail has already been selected.

---

## 10. Principal Technical Risks and Mitigations

| Risk | Potential impact | Mitigation |
|---|---|---|
| Weak tenant isolation | Exposure of company information | Composite constraints, authorization policies, and isolation tests |
| Direct cross-module database access | Tight coupling and inconsistent rules | Module ownership and explicit contracts |
| Incorrect accounting behavior | Financial misstatements | Accounting invariants and controlled posting |
| Untraceable document processing | Loss of evidence and reconciliation difficulties | Original XML preservation and source references |
| Duplicate external imports | Duplicate documents or accounting operations | Idempotency and deduplication |
| Unverified DIAN assumptions | Failed integration or non-compliant behavior | Validate against applicable official technical documentation |
| Unsafe formula execution | Arbitrary code execution | Restricted formula language and AST |
| Dependency cycles | Invalid or non-terminating calculations | DAG validation and cycle detection |
| Irreproducible model results | Loss of analytical reliability | Versioned inputs and execution snapshots |
| Background job failures | Incomplete or duplicated processing | Job state, retries, idempotency, and observability |
| Premature infrastructure complexity | Increased maintenance burden | Introduce infrastructure according to demonstrated requirements |
| Insufficient automated testing | Undetected regressions | Quality gates across all implementation phases |

---

## 11. Definition of Done

A feature or module is considered complete only when the following applicable conditions are satisfied:

1. Its responsibilities match the approved architecture.
2. Its data model and persistence constraints are implemented.
3. Its application services enforce the relevant business rules.
4. Its API and module contracts are documented.
5. Its authorization and tenant boundaries are enforced.
6. Its audit and traceability requirements are implemented.
7. Its error handling is consistent.
8. Its idempotency requirements are defined and tested.
9. Its automated tests pass.
10. Its documentation is updated.
11. Its migrations are reproducible.
12. Its integration behavior is validated.
13. Its operational implications are understood.

A user interface or endpoint working in isolation is not sufficient evidence of module completion.

---

## 12. Roadmap Governance

The roadmap is a controlled implementation plan and must evolve when technical evidence requires a change.

Changes to the roadmap must preserve the approved architecture unless a formal architectural decision is made.

The following rules apply:

- Do not skip foundational dependencies without documenting the reason.
- Do not implement business rules in the frontend.
- Do not create unapproved cross-module dependencies.
- Do not silently modify the approved data model.
- Do not weaken accounting or tenant-isolation guarantees for implementation convenience.
- Do not introduce microservices without an explicit ADR.
- Do not treat a future capability as implemented merely because its contract or design exists.
- Update the roadmap when a phase changes materially.
- Record significant architectural changes through the ADR process.

Each completed phase should have a corresponding implementation record identifying its deliverables, tests, migrations, and unresolved issues.

---

## 13. Final Completion Criteria

The roadmap is considered fully executed when FLUFF satisfies all of the following conditions:

### Platform foundations

- Stable backend and frontend applications.
- Reliable PostgreSQL persistence.
- Reproducible migrations.
- Organization-aware identity and authorization.
- Independent organization subscriptions.
- Audit and traceability foundations.

### Electronic document acquisition

- Validated DIAN integration.
- Controlled SOAP communication.
- Electronic document acquisition and processing.
- Original XML preservation.
- Document validation and traceability.

### Accounting and financial information

- Complete accounting workflows.
- Double-entry enforcement.
- Posting and reversal controls.
- Financial statement generation.
- Historical financial information and reconciliation.

### Financial modeling

- Variable management.
- Controlled formula execution.
- Dependency graph validation.
- Versioned financial models.
- Reproducible executions.
- Visual model connections.
- Historical and projected cash flow.

### User experience and analytics

- Integrated application workflows.
- Permission-aware interfaces.
- Financial dashboards.
- Analytical queries and drill-down.
- Consistent error handling and notifications.

### Production readiness

- Automated testing.
- Security validation.
- Tenant-isolation verification.
- Monitoring and alerting.
- Background job reliability.
- Backup and restoration procedures.
- Documented deployment and recovery processes.

---

## 14. Related Documents

This roadmap must be interpreted together with:

1. General Architecture.
2. Functional Architecture.
3. Entity Relationship Model.
4. Data Dictionary.
5. Relationship Matrix.
6. Security and Multi-Tenancy.
7. Module Communication Contracts.
8. Architecture Decision Records.

The roadmap defines implementation order. It does not replace the functional, data, security, or communication specifications established in those documents.

---

**End of Document 08 — Technical Roadmap**