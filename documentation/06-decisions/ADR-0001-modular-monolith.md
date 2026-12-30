# Document 09 — Architecture Decision Records (ADR)

**Project:** FLUFF  
**Document:** Architecture Decision Records  
**Version:** 1.0.0  
**Status:** Accepted  
**Document Type:** Architecture Governance  
**Last Updated:** December 2026

---

# ADR-0001 — Modular Monolith Architecture

**Status:** Accepted  
**Decision Date:** December 2026  
**Decision Owners:** FLUFF Architecture and Engineering  
**Related Documents:**
- General Architecture
- Functional Architecture
- Entity Relationship Model
- Data Dictionary
- Relationship Matrix
- Security and Multi-Tenancy
- Module Communication Contracts
- Technical Roadmap

## 1. Context

FLUFF is a multi-tenant financial and accounting SaaS platform designed to manage accounting information, electronic documents, financial statements, financial models, cash flow, and financial analytics.

The platform comprises multiple business capabilities with different responsibilities, data requirements, processing patterns, and levels of complexity.

Its principal modules include:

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

Although these modules are logically independent, they require significant coordination.

For example:

- Electronic document processing must provide validated information to accounting workflows.
- Accounting must provide reliable financial facts to the Financial Statement Engine.
- Financial statements and accounting data must provide inputs to financial models.
- Variables and formulas must be evaluated through a dependency execution mechanism.
- Financial model executions must produce traceable results for analytics and cash flow analysis.
- All business operations must respect organization ownership, permissions, and audit requirements.

The architecture must therefore support modularity without introducing unnecessary distributed-system complexity during the initial development and operation of the platform.

The project requires a structure that supports:

- Clear business-module ownership.
- Controlled communication between modules.
- Reliable transactional operations.
- Strong data integrity.
- Organization-level isolation.
- Automated testing.
- Independent internal evolution.
- Future scalability.
- A possible future transition to distributed services when justified.

## 2. Decision Drivers

The architectural decision must prioritize the following requirements.

### 2.1 Domain separation

Each module must own its business responsibilities and enforce its own rules.

### 2.2 Data integrity

Financial and accounting operations require reliable transactions and strict integrity guarantees.

### 2.3 Controlled communication

Modules must communicate through explicit application interfaces, commands, queries, and domain events rather than uncontrolled internal dependencies.

### 2.4 Operational simplicity

The initial deployment and infrastructure must remain manageable without requiring a distributed architecture prematurely.

### 2.5 Development efficiency

The architecture must allow the platform to evolve without introducing unnecessary deployment, networking, and distributed transaction overhead.

### 2.6 Scalability

The architecture must permit horizontal application scaling and selective extraction of modules into independent services if future requirements justify it.

### 2.7 Testability

Modules must be testable independently at the application and domain levels, with integration tests validating their contracts.

### 2.8 Security and multi-tenancy

Organization context, authorization, and tenant isolation must be enforced consistently across module boundaries.

## 3. Considered Alternatives

### Option A — Modular Monolith

A single deployable backend application organized into modules with explicit responsibilities, interfaces, and communication contracts.

Each module owns its business rules and internal application logic. Modules may share the same PostgreSQL database while maintaining controlled access to one another's data.

**Advantages**

- Simpler deployment and infrastructure.
- Lower operational complexity.
- Easier transactional consistency for operations that require a single database transaction.
- Reduced network communication overhead.
- Easier local development and debugging.
- Clear domain boundaries can be established before distributed deployment is necessary.
- Modules can be tested independently.
- Supports future service extraction if boundaries are respected.

**Disadvantages**

- Requires architectural discipline to prevent internal coupling.
- A shared deployment can make releases affect multiple modules.
- A shared database can encourage unauthorized cross-module access if ownership rules are not enforced.
- Scaling an individual module independently is more limited than in a distributed architecture.

### Option B — Microservices Architecture

Each major business module is deployed as an independent service with its own deployment lifecycle and communication interfaces.

**Advantages**

- Independent deployment.
- Independent scaling.
- Greater infrastructure and technology flexibility.
- Strong deployment isolation between services.

**Disadvantages**

- Introduces distributed communication and failure handling.
- Requires more complex observability and operational infrastructure.
- Increases deployment and infrastructure costs.
- Introduces distributed transaction and eventual-consistency concerns.
- Makes local development and integration testing more complex.
- Requires mature service boundaries before independent deployment is beneficial.

### Option C — Traditional Layered Monolith Without Module Boundaries

A single application organized primarily by technical layers, such as controllers, services, and repositories, without strong business-module ownership.

**Advantages**

- Simple initial project structure.
- Familiar implementation pattern.
- Low initial architectural overhead.

**Disadvantages**

- Business responsibilities can become distributed across unrelated packages.
- Dependencies can become difficult to control.
- Business rules may be duplicated.
- Modules become harder to isolate and test.
- Future separation becomes more expensive.

## 4. Decision

**FLUFF will adopt a Modular Monolith Architecture as its initial backend architecture.**

The backend will be delivered as a single application organized into well-defined business modules.

Each module must have:

- Explicit business ownership.
- Defined domain responsibilities.
- Its own application services and use cases.
- Controlled persistence access.
- Defined interfaces for communication.
- Explicit dependencies on other modules.
- Automated tests for its business rules and contracts.

The application may use a shared PostgreSQL database, but sharing a database does not grant unrestricted access to another module's internal persistence structures.

Modules must interact through the communication mechanisms defined in the Module Communication Contracts document.

The initial architecture will not require independent microservice deployment.

## 5. Architectural Rules

The following rules are mandatory.

### 5.1 Module ownership

Each module is responsible for enforcing the business rules associated with its domain.

Examples:

| Module | Ownership |
|---|---|
| Identity and Access Management | Authentication, user identity, authorization |
| Organization Management | Organizations, memberships, organization context |
| Data Acquisition | External service communication and acquisition workflows |
| Electronic Document Processing | XML parsing, validation, and normalized documents |
| Accounting Core | Accounts, accounting periods, journal entries, posting, reversals |
| Financial Statement Engine | Financial statement templates, mappings, and calculations |
| Variable Manager | Variable definitions, values, types, units, and provenance |
| Formula Engine | Formula parsing, validation, and calculation |
| Dependency Engine | Dependency graph validation and execution planning |
| Financial Modeling Engine | Models, versions, scenarios, and execution results |
| Cash Flow Engine | Historical and projected cash flow calculations |
| Analytics Engine | Analytical queries, indicators, and dashboard data |
| Subscription Management | Plans, subscriptions, and entitlements |
| Audit and Traceability | Audit records and operation traceability |

A module must not assume ownership of another module's business rules.

### 5.2 Dependency direction

Dependencies must be explicit and controlled.

A module must not import another module's internal implementation merely to reuse a database model or bypass its business rules.

Cross-module interactions must use approved contracts.

The architecture must prevent circular dependencies between business modules.

### 5.3 Communication mechanisms

Modules may communicate through:

- Application service interfaces.
- Commands.
- Queries.
- Domain events.
- Explicit DTOs.
- Defined integration contracts.

The communication mechanism must be selected according to the business operation.

Synchronous communication is appropriate when the caller requires an immediate result.

Asynchronous communication is appropriate when an operation can be processed independently or when reliable event-driven execution is required.

### 5.4 Persistence ownership

Each module owns the rules governing its business data.

A shared database may contain tables belonging to different modules, but:

- A module must not directly update another module's tables.
- Cross-module reads must use approved query interfaces or projections.
- Cross-module relationships must follow the approved data model.
- Critical referential integrity must be enforced at the database level where appropriate.
- Database migrations must preserve module ownership and relational integrity.

Database schemas may be used to reinforce ownership where the implementation benefits from them, but schema separation alone does not replace application-level module boundaries.

### 5.5 Transaction boundaries

A business operation must define its transaction boundary explicitly.

Operations that modify multiple records within one module should use an appropriate database transaction.

Cross-module operations must not silently depend on arbitrary access to another module's persistence layer.

When an operation spans asynchronous processing or requires reliable event publication, the implementation must use the approved event and transaction strategy, including the Transactional Outbox where appropriate.

Distributed transactions are not part of the initial architecture.

### 5.6 Multi-tenancy

All organization-owned data must preserve tenant ownership.

Module boundaries must not weaken organization authorization.

Every organization-scoped operation must use the verified organization context.

The application must prevent cross-organization access through:

- Authorization policies.
- Tenant-aware query patterns.
- Database constraints.
- Composite relationships where appropriate.
- Automated tenant-isolation tests.

### 5.7 Error handling

Errors must be classified and communicated through explicit contracts.

A module must not expose its internal implementation details as part of another module's public interface.

Business validation errors, authorization failures, infrastructure failures, and external integration errors must remain distinguishable.

### 5.8 Audit and traceability

Significant operations must preserve the actor, organization, operation, affected resource, timestamp, and correlation context.

Module boundaries must preserve correlation and causation identifiers where applicable.

## 6. Application Structure

The exact package layout may evolve, but the backend must preserve a structure conceptually equivalent to:

```text
backend/
└── app/
    ├── main.py
    ├── core/
    │   ├── config.py
    │   ├── security.py
    │   ├── logging.py
    │   ├── exceptions.py
    │   └── context.py
    │
    ├── database/
    │   ├── base.py
    │   ├── session.py
    │   └── migrations/
    │
    ├── modules/
    │   ├── identity/
    │   ├── organizations/
    │   ├── subscriptions/
    │   ├── audit/
    │   ├── data_acquisition/
    │   ├── electronic_documents/
    │   ├── accounting/
    │   ├── financial_statements/
    │   ├── variables/
    │   ├── formulas/
    │   ├── dependencies/
    │   ├── financial_modeling/
    │   ├── cash_flow/
    │   └── analytics/
    │
    ├── api/
    │   └── v1/
    │
    └── shared/
        ├── contracts/
        ├── events/
        ├── identifiers/
        └── types/
```

This is a conceptual target structure, not a claim that every directory or module has already been implemented.

Each module may organize its internal code into domain, application, infrastructure, and API components according to its complexity.

Shared code must contain genuinely cross-cutting abstractions. It must not become a general-purpose location for business rules that belong to individual modules.

## 7. Database Strategy

The initial architecture will use one PostgreSQL database for the modular monolith.

The database may contain tables owned by different modules.

The following rules apply:

1. Each module must have identifiable ownership of its tables.
2. Modules must not bypass another module's application contracts to modify its data.
3. Cross-module references must use stable identifiers and approved relationships.
4. Database constraints must protect critical integrity rules.
5. Migrations must be version-controlled through Alembic.
6. Transaction boundaries must be explicit.
7. Tenant ownership must be enforced consistently.
8. Read models and projections may be introduced for analytical or performance purposes without changing the authoritative ownership of the source data.

The shared database is an implementation choice for the modular monolith, not a commitment that all future services must continue sharing one database.

## 8. Deployment Strategy

The initial backend will be deployed as one application.

Background workers may be deployed as separate execution processes when required, but they remain part of the same modular application architecture and must respect the same module boundaries.

The initial deployment model may therefore include:

- Backend API application.
- Background job workers.
- PostgreSQL.
- Redis when required by background processing.
- Object storage for documents and files.
- Frontend application.

Separating the API and worker processes does not automatically make the system a microservices architecture.

Independent deployment and scaling of business modules will require a separate architectural decision.

## 9. Testing Strategy

The modular monolith must support multiple levels of automated testing.

### 9.1 Unit tests

Validate domain rules and application behavior without requiring the entire application infrastructure.

### 9.2 Module integration tests

Validate persistence and interactions within individual modules.

### 9.3 Contract tests

Validate communication interfaces and DTOs between modules.

### 9.4 Cross-module integration tests

Validate complete business flows involving multiple modules.

Examples:

- Electronic document processing to accounting.
- Accounting to financial statements.
- Financial statements to financial modeling.
- Variables to formulas and dependency execution.
- Financial modeling to cash flow and analytics.

### 9.5 Security and isolation tests

Validate organization context, authorization, membership revocation, and tenant isolation.

### 9.6 Accounting invariants

Validate double-entry balance, posting restrictions, period locks, and reversal behavior.

The architecture must make it possible to test modules independently while also validating their integration.

## 10. Consequences

### 10.1 Positive consequences

- Reduced initial operational complexity.
- Clear business-module responsibilities.
- Easier local development.
- Simpler transactional operations.
- Consistent domain logic.
- Lower initial infrastructure requirements.
- Controlled cross-module communication.
- A defined path toward future service extraction.

### 10.2 Negative consequences

- Modules share a deployment lifecycle.
- Independent module scaling is limited.
- Architectural discipline is necessary to avoid a tightly coupled monolith.
- Shared database management requires careful ownership and migration governance.
- A defect in shared application infrastructure may affect multiple modules.

### 10.3 Accepted trade-offs

These limitations are accepted because the immediate priority is to establish a reliable, modular, and maintainable financial platform without introducing distributed-system complexity before it is justified.

The architecture must nevertheless preserve the boundaries necessary for future evolution.

## 11. Future Microservice Extraction Criteria

A module may be considered for extraction into an independent service only when there is a documented technical or business justification.

Potential triggers include:

- Sustained independent scaling requirements.
- Distinct availability or fault-isolation requirements.
- Independent deployment requirements.
- Significant differences in processing workload.
- Organizational ownership requiring separate release cycles.
- Clear operational benefits that exceed distributed-system costs.

Before extraction, the module must have:

1. Stable business ownership.
2. Explicit application and integration contracts.
3. Controlled dependencies.
4. A defined data ownership strategy.
5. No uncontrolled direct access from other modules.
6. Idempotent communication where required.
7. Observability and correlation support.
8. Contract and integration tests.
9. A migration and compatibility strategy.

Extraction must be performed through a separate Architecture Decision Record.

A microservice must not be created merely to follow a technology trend or because a module has its own directory.

## 12. Rejected Alternatives

The following alternatives are rejected for the initial implementation:

- Deploying every business module as an independent microservice.
- Allowing unrestricted cross-module database access.
- Building a traditional layered monolith without business ownership boundaries.
- Implementing distributed transactions as a default integration mechanism.
- Treating frontend modules as the authoritative location for business rules.
- Introducing independent databases for each module before a concrete requirement exists.

These alternatives may be reconsidered only through an explicit architectural review.

## 13. Implementation Impact

This decision affects the following implementation areas:

| Area | Required action |
|---|---|
| Backend structure | Organize code by business module |
| Database | Establish table ownership and migration conventions |
| Persistence | Enforce controlled access to module-owned data |
| Application services | Expose explicit module interfaces |
| API | Keep external API contracts separate from internal domain models |
| Events | Implement shared event metadata and controlled publication |
| Transactions | Define explicit transaction boundaries |
| Security | Enforce organization context across modules |
| Testing | Implement module, contract, and integration tests |
| Deployment | Begin with a single backend application |
| Infrastructure | Introduce workers and external infrastructure as required |
| Documentation | Maintain module boundaries and communication contracts |

## 14. Review Conditions

This ADR must be reviewed if:

- The modular boundaries become insufficient for the platform's requirements.
- A module requires independent deployment or scaling.
- Database ownership cannot be maintained.
- Cross-module transactions become a significant architectural limitation.
- Operational requirements change substantially.
- A new architectural decision conflicts with this document.

Any change to this decision must be recorded in a new ADR or an explicit superseding version.

## 15. Final Decision Statement

FLUFF will be implemented initially as a **Modular Monolith** using Python, FastAPI, SQLAlchemy, and PostgreSQL.

The application will contain independently organized business modules with explicit responsibilities, controlled communication, persistence ownership, and automated contract testing.

The architecture prioritizes data integrity, tenant isolation, financial correctness, traceability, and maintainability.

Microservices are not part of the initial deployment architecture. Future service extraction remains possible when supported by measurable technical or operational requirements and approved through a separate Architecture Decision Record.

---

# ADR Register

The following register tracks the architectural decisions established for FLUFF.

| ADR | Decision | Status |
|---|---|---|
| ADR-0001 | Modular Monolith Architecture | Accepted |

Future decisions must receive a unique sequential identifier.

Recommended future ADR topics include:

- Authentication and Session Management.
- Organization-Level Authorization and Tenant Isolation.
- Database Identifier and Persistence Conventions.
- Audit and Event Traceability.
- DIAN SOAP Integration Strategy.
- Electronic Document Storage.
- Accounting Posting and Reversal Policies.
- Financial Formula Language.
- Dependency Graph Execution.
- Background Job and Event Processing.
- Financial Model Execution Snapshots.
- Production Deployment and Infrastructure.

These topics are candidates for future decisions, not decisions already approved by this ADR.

---

**End of Document 09 — Architecture Decision Records**