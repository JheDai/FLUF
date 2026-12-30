# FLUFF — Module Communication Contracts

**Version:** 1.1.0  
**Status:** Draft  
**Document:** 07 — Module Communication Contracts  
**Architecture:** Modular Monolith

---

## 1. Purpose

This document defines the communication contracts, integration mechanisms and dependency rules governing the internal modules of FLUFF.

FLUFF follows a modular monolith architecture. All modules operate within a single application deployment while maintaining independent business responsibilities, explicit data ownership and well-defined communication interfaces.

The purpose of this document is to ensure that modules can collaborate without becoming tightly coupled to each other's internal implementations.

It establishes:

- Module ownership boundaries.
- Synchronous and asynchronous communication.
- Command and Query contracts.
- Data Transfer Objects.
- Organization execution context.
- Domain event structures.
- Transaction management.
- Dependency rules.
- Error handling.
- Idempotency.
- Contract versioning.
- Integration and contract testing.

## 2. Architectural Principles

The following principles govern all module interactions:

1. Explicit module boundaries.
2. High cohesion and low coupling.
3. Single ownership of business data.
4. Contract-based communication.
5. Separation of domain logic and infrastructure.
6. Organization-aware operations.
7. Transactional consistency.
8. Predictable error handling.
9. Complete business traceability.
10. No circular module dependencies.
11. Idempotent processing where retries are possible.
12. Backward compatibility for non-breaking contract changes.

## 3. Module Ownership

Each module owns its business logic and the persistence operations associated with its domain.

The database may be shared by all modules, but shared physical storage does not imply shared ownership.

Other modules must not directly modify data owned by another module.

Cross-module operations must use the owning module's public application interfaces.

### 3.1. Data Ownership Matrix

| Module | Owned entities and responsibilities |
|---|---|
| Identity and Access Management | Users, roles, permissions, role assignments |
| Organization Management | Organizations, organization memberships |
| Subscription Management | Plans, plan features, subscriptions, usage |
| Data Acquisition | External connections, import jobs, acquisition workflows |
| DIAN Integration | DIAN communication, authentication, service requests and responses |
| Electronic Document Processing | Electronic documents, files, parties, lines, taxes, validation results |
| Accounting Core | Charts of accounts, accounts, periods, journal entries, journal entry lines |
| Financial Statement Engine | Statement templates, mappings, statement runs and results |
| Financial Modeling Engine | Financial models, versions, scenarios and executions |
| Variable Manager | Variables, variable versions, values and model bindings |
| Formula Engine | Formulas, formula versions and formula inputs |
| Dependency Engine | Dependency graphs, edges and execution plans |
| Model Connections Canvas | Model canvases, visual nodes and visual edges |
| Cash Flow Engine | Cash flow categories, mappings and calculation results |
| Analytics and Dashboard Engine | Dashboards and dashboard widgets |
| Audit and Traceability | Audit events and audit persistence |

The DIAN Integration module coordinates external communication. Data Acquisition coordinates the broader acquisition workflow. Electronic Document Processing owns the normalized document lifecycle.

### 3.2. Ownership Rules

- Each module defines its own public interfaces.
- A module must not access another module's private repositories.
- A module must not bypass another module's business validations.
- Shared database access must respect module ownership.
- Cross-module reads must use public query interfaces.
- Cross-module writes must use public commands or application services.

## 4. Communication Mechanisms

FLUFF will support three primary communication mechanisms:

1. Synchronous application services.
2. Asynchronous domain events.
3. Background job execution.

The communication mechanism must be selected according to the business operation and its consistency requirements.

### 4.1. Synchronous Communication

Synchronous communication is used when the caller requires an immediate response.

Examples:

- Validating organization membership.
- Retrieving an accounting account.
- Obtaining account balances.
- Validating an accounting period.
- Checking subscription capabilities.
- Resolving variable values.
- Evaluating formulas.
- Retrieving financial statement information.

Synchronous communication must use public application contracts.

### 4.2. Asynchronous Communication

Asynchronous communication is used when a completed business operation must trigger additional processing without requiring the original request to wait for all consumers.

Examples:

- Electronic document imported.
- Electronic document validated.
- Journal entry posted.
- Journal entry reversed.
- Financial statement generated.
- Financial model executed.
- Organization membership revoked.

Events represent facts that have already occurred. They must not be used to represent operations that have not yet succeeded.

### 4.3. Background Jobs

Background jobs are used for operations requiring extended processing time or independent execution.

Examples:

- Bulk electronic document imports.
- XML document processing.
- DIAN synchronization.
- Large financial statement generation.
- Financial model execution.
- Dashboard aggregation.
- Scheduled data synchronization.

Celery and Redis are the planned infrastructure components for background job processing.

Background jobs must preserve the originating organization and execution context.

## 5. Command and Query Contracts

Public module interfaces must distinguish between operations that change business state and operations that retrieve information.

### 5.1. Command Contracts

A Command requests a business operation that may change application state.

Examples:

- `CreateJournalEntry`
- `PostJournalEntry`
- `ReverseJournalEntry`
- `ImportElectronicDocument`
- `CreateFinancialModel`
- `ExecuteFinancialModel`
- `RevokeOrganizationMembership`

Commands must:

- Have an explicit name.
- Define required input fields.
- Validate organization context.
- Validate the actor's permissions.
- Execute the owning module's business rules.
- Define transaction requirements.
- Return a structured result or business error.
- Define idempotency requirements where applicable.

### 5.2. Query Contracts

A Query retrieves information without modifying business state.

Examples:

- `GetAccountBalance`
- `GetJournalEntry`
- `GetElectronicDocument`
- `GetFinancialStatement`
- `GetVariableValue`
- `GetFinancialModelExecution`

Queries must:

- Define the requested information.
- Apply organization-level access restrictions.
- Return explicit response DTOs.
- Avoid exposing internal ORM entities.
- Avoid modifying business state.

### 5.3. Command Contract Example

**Command:** `PostJournalEntry`

**Provider:** Accounting Core  
**Consumer:** Accounting application workflow

Input:

- Organization identifier.
- Actor identifier.
- Journal entry identifier.
- Idempotency key.
- Correlation identifier.

Business validations:

- The journal entry belongs to the organization.
- The accounting period is open.
- The referenced accounts are valid.
- The journal entry contains valid lines.
- Total debits equal total credits.
- The entry has not already been posted.

Output:

- Journal entry identifier.
- Posting status.
- Posting timestamp.
- Accounting period.
- Resulting operation identifier.

A successful command must persist the accounting operation and its audit information consistently.

### 5.4. Query Contract Example

**Query:** `GetAccountBalance`

**Provider:** Accounting Core  
**Consumer:** Financial Statement Engine

Input:

- Organization identifier.
- Account identifier.
- Accounting date or period.
- Currency, when applicable.
- Balance calculation criteria.

Output:

- Account identifier.
- Opening balance.
- Debit movements.
- Credit movements.
- Closing balance.
- Currency.
- Reference period.

The response must distinguish balances at a specific date from movements during a period.

## 6. Data Transfer Objects (DTOs)

DTOs define the structure of information exchanged between modules.

Pydantic models will be used for DTO definitions and validation.

DTOs must:

- Define explicit field names and data types.
- Identify required and optional fields.
- Preserve monetary precision using Decimal.
- Include organization context where applicable.
- Avoid exposing ORM entities.
- Avoid exposing sensitive information.
- Validate input before business processing.

Example:

```python
from decimal import Decimal
from uuid import UUID
from pydantic import BaseModel

class ElectronicDocumentData(BaseModel):
    document_id: UUID
    organization_id: UUID
    document_type: str
    document_number: str
    currency: str
    total_amount: Decimal
```

The Accounting Core may consume this DTO when preparing an accounting classification.

It must not depend on the internal database representation of Electronic Document Processing.

## 7. Organization and Execution Context

Every organization-specific operation must execute within an explicit organizational context.

### 7.1. Operation Context

The standard context should contain:

```python
from datetime import datetime
from uuid import UUID
from pydantic import BaseModel

class OperationContext(BaseModel):
    organization_id: UUID
    actor_id: UUID | None
    correlation_id: UUID
    causation_id: UUID | None = None
    origin: str
    occurred_at: datetime
```

### 7.2. Context Rules

- The organization identifier must be validated against the authenticated user's membership.
- The client must not be trusted to establish authorization merely by supplying an organization identifier.
- The acting user must be identifiable when an operation is performed on behalf of a user.
- System-generated operations must identify their system actor or execution origin.
- Correlation identifiers must be preserved across related operations.
- Causation identifiers must identify the immediate operation or event that triggered another operation.
- Background jobs must preserve the originating context or explicitly establish a system execution context.

An operation must never inherit an organization context from an unrelated request or execution.

## 8. Domain Events

### 8.1. Event Definition

A domain event represents a business fact that has already occurred.

Event names should describe completed operations.

Examples:

- `ElectronicDocumentImported`
- `ElectronicDocumentValidated`
- `JournalEntryPosted`
- `JournalEntryReversed`
- `FinancialStatementGenerated`
- `FinancialModelExecuted`
- `OrganizationMemberRevoked`

### 8.2. Standard Event Structure

All domain events must follow a consistent metadata structure.

```python
from datetime import datetime
from typing import Any
from uuid import UUID
from pydantic import BaseModel

class DomainEvent(BaseModel):
    event_id: UUID
    event_type: str
    event_version: int
    organization_id: UUID
    actor_id: UUID | None
    correlation_id: UUID
    causation_id: UUID | None
    occurred_at: datetime
    payload: dict[str, Any]
```

### 8.3. Event Ownership

The module responsible for a business operation owns the corresponding event.

Examples:

- Accounting Core owns `JournalEntryPosted`.
- Electronic Document Processing owns `ElectronicDocumentImported`.
- Financial Modeling Engine owns `FinancialModelExecuted`.
- Organization Management owns `OrganizationMemberRevoked`.

Consumers must not redefine events owned by another module.

### 8.4. Event Processing

Event consumers must support idempotent processing.

Repeated delivery of the same event must not create duplicate business records or unintended duplicate operations.

Event processing must preserve:

- Event identifier.
- Organization identifier.
- Correlation identifier.
- Causation identifier.
- Event version.
- Processing status.

The initial event delivery strategy must not assume exactly-once execution. Consumers must be designed to handle repeated delivery safely.

## 9. Transaction Management

### 9.1. Transaction Ownership

The application service coordinating a business operation is responsible for defining its transaction boundary.

Transactions must be managed through a clear application-level unit of work.

A business operation must not leave the system in an inconsistent or partially completed state.

### 9.2. Accounting Transactions

Accounting operations require strict transactional consistency.

Posting a journal entry must include:

1. Validation of organization ownership.
2. Validation of the accounting period.
3. Validation of the accounts.
4. Validation of journal entry lines.
5. Verification that total debits equal total credits.
6. Persistence of the journal entry status.
7. Persistence of the accounting lines.
8. Persistence of the corresponding audit information.
9. Registration of the event for subsequent publication.

The operation must fail if any mandatory validation or persistence operation fails.

### 9.3. Transactional Outbox

The Transactional Outbox pattern is the proposed mechanism for reliable event publication.

The business operation and its outgoing event record must be persisted within the same database transaction.

A separate publisher process can subsequently deliver pending events to their consumers.

This prevents an event from being published for a transaction that ultimately fails.

The outbox must support:

- Pending event records.
- Publication status.
- Retry handling.
- Processing timestamps.
- Event identifiers.
- Idempotent consumption.

The outbox is a planned architectural capability and must not be considered implemented until its schema and processing mechanism are developed and tested.

### 9.4. Cross-Module Transactions

Operations involving multiple modules must be coordinated by an application service.

The preferred approach is to keep strongly consistent operations within a single database transaction when possible.

Long-running operations must not hold database transactions open while waiting for external services.

When a workflow spans independent asynchronous operations, it must define:

- Intermediate states.
- Retry behavior.
- Failure handling.
- Compensation requirements, where applicable.

## 10. Module Dependency Rules

Modules must communicate through their public contracts.

The following dependencies are prohibited:

- Direct modification of another module's entities.
- Importing another module's private repositories.
- Circular application service dependencies.
- Cross-module business logic duplication.
- Direct dependence on another module's ORM implementation.
- Publication of business events before transaction confirmation.
- Bypassing another module's validation rules.

### 10.1. Dependency Direction

The preferred dependency direction is:

```text
Presentation Layer
        |
Application Services
        |
Public Module Contracts
        |
Domain Logic
        |
Infrastructure Implementations
```

Infrastructure implementations must support the application and domain contracts without defining business rules.

### 10.2. Shared Kernel

A limited shared kernel may contain common technical abstractions.

Examples:

- UUID identifiers.
- Monetary value objects.
- Currency types.
- Operation context.
- Domain event metadata.
- Common error structures.
- Date and time abstractions.

The shared kernel must not become a repository for unrelated business logic.

Business concepts must remain owned by their respective modules.

## 11. Electronic Document to Accounting Contract

### 11.1. Responsibilities

Electronic Document Processing is responsible for:

- Parsing electronic documents.
- Normalizing document information.
- Validating document structure.
- Extracting parties, lines and taxes.
- Preserving original document references.
- Providing normalized document information.

Accounting Core is responsible for:

- Applying accounting rules.
- Determining accounting accounts.
- Preparing journal entries.
- Validating double-entry accounting.
- Posting accounting records.
- Preserving source document references.

### 11.2. Communication Flow

```text
DIAN Integration
       |
Data Acquisition
       |
Electronic Document Processing
       |
Normalized Document
       |
Accounting Classification
       |
Accounting Core
       |
Journal Entry
```

### 11.3. Business Rules

An electronic invoice does not automatically constitute a posted journal entry.

Document acquisition, document validation, accounting classification and accounting recognition are distinct operations.

A document may exist without a corresponding journal entry.

Accounting entries must preserve references to their source documents.

## 12. Accounting to Financial Statements Contract

The Financial Statement Engine consumes accounting information through public Accounting Core query contracts.

Required information may include:

- Account identifiers.
- Account classifications.
- Opening balances.
- Period movements.
- Closing balances.
- Currency.
- Accounting period.
- Organization identifier.

The Financial Statement Engine must not modify accounting records.

Financial statements must distinguish between:

- Stock: balances at a specific date.
- Flow: movements during a period.

The generated statement must preserve its reporting period, template version and execution context.

## 13. Accounting and Financial Statements to Financial Modeling

The Financial Modeling Engine may consume actual accounting information through the Variable Manager or dedicated read interfaces.

Sources may include:

- Accounting Core balances and movements.
- Generated financial statement results.
- External financial information.
- Manually entered assumptions.

Actual accounting information must remain distinguishable from projected and budgeted information.

The Financial Modeling Engine must not modify posted journal entries or historical financial statements.

Model execution results must preserve references to:

- The relevant model version.
- The input snapshot.
- The source data.
- The execution context.
- The execution timestamp.

## 14. Variable and Formula Contracts

### 14.1. Variable Manager

The Variable Manager provides standardized access to:

- Variable definitions.
- Variable values.
- Data types.
- Units.
- Temporal characteristics.
- Data provenance.
- Variable versions.

The Variable Manager is responsible for resolving the values requested by consuming modules.

### 14.2. Formula Engine

The Formula Engine receives validated inputs and evaluates supported expressions.

It returns:

- Calculated value.
- Result data type.
- Result unit.
- Evaluation status.
- Validation errors, when applicable.

Formula evaluation must use a defined expression language rather than arbitrary executable code.

### 14.3. Dependency Engine

The Dependency Engine is responsible for:

- Registering dependencies.
- Validating dependency relationships.
- Detecting cycles.
- Determining execution order.
- Producing execution plans.

The initial implementation will use directed acyclic graphs (DAGs).

Cyclic dependencies must be rejected unless a future architectural decision explicitly introduces iterative calculation capabilities.

## 15. Financial Model Execution Contract

The Financial Modeling Engine coordinates financial model execution.

The execution process may involve:

1. Loading the requested model version.
2. Loading the selected scenario.
3. Resolving variable inputs.
4. Validating data types, units and temporal compatibility.
5. Validating dependencies.
6. Generating an execution plan.
7. Evaluating formulas.
8. Calculating results.
9. Persisting the execution results.
10. Preserving the input snapshot.
11. Recording the execution event.

The Canvas provides the visual representation of model connections but does not replace backend execution logic.

The backend remains authoritative for dependency validation and execution.

## 16. Cash Flow and Analytics Contracts

### 16.1. Cash Flow Engine

The Cash Flow Engine consumes accounting information through Accounting Core query contracts.

It may also consume relevant classifications and mappings maintained by its own module.

It is responsible for transforming accounting information into cash flow classifications and calculated results.

It must not modify source accounting records.

### 16.2. Analytics and Dashboard Engine

The Analytics and Dashboard Engine consumes information through public query contracts or approved read models.

Dashboard widgets must not bypass organization-level authorization.

Aggregated information must preserve the distinction between actual, budgeted and projected values.

Analytics operations must not modify accounting records or financial model source data.

## 17. Subscription and Authorization Contracts

Subscription Management exposes contracts for determining the capabilities available to an organization.

Examples:

- `GetSubscriptionStatus`
- `CheckOrganizationFeature`
- `CheckUsageLimit`

Business modules may request subscription validation before executing restricted operations.

Subscription eligibility does not grant user authorization.

Every operation must independently validate:

1. Organization subscription eligibility.
2. User membership.
3. Required user permissions.
4. Organization data ownership.

An accounting firm's subscription does not automatically grant commercial capabilities to its client organizations.

## 18. Error Handling

Modules must return structured business errors.

A standard error response should include:

- Error code.
- Human-readable message.
- Error category.
- Relevant validation details.
- Correlation identifier.

Example:

```json
{
  "code": "ACCOUNTING_ENTRY_UNBALANCED",
  "message": "Total debits must equal total credits.",
  "category": "business_validation",
  "correlation_id": "..."
}
```

### 18.1. Error Categories

Initial error categories include:

- `validation`
- `business_validation`
- `authorization`
- `not_found`
- `conflict`
- `external_integration`
- `infrastructure`
- `internal`

### 18.2. Error Rules

- Internal exceptions must be translated into defined application errors at module boundaries.
- Sensitive implementation details must not be exposed to API consumers.
- External integration errors must preserve relevant diagnostic information without exposing credentials.
- Failed operations must not leave partially persisted business records.
- Errors must retain correlation identifiers for traceability.

## 19. Idempotency

Operations that may be retried must define idempotency requirements.

Examples include:

- Electronic document imports.
- DIAN acquisition requests.
- Background job execution.
- Event consumption.
- Journal entry posting requests.
- Journal entry reversal requests.
- Financial model execution requests.

Repeated requests must not create unintended duplicate records.

Idempotency mechanisms may include:

- Idempotency keys.
- Unique business identifiers.
- Document hashes.
- Event identifiers.
- Processing records.

The idempotency scope must include the relevant organization context.

The exact persistence mechanism must be defined for each operation.

## 20. Audit Integration

Modules responsible for relevant business operations must produce audit information.

Audit records must identify:

- Organization.
- Actor.
- Operation.
- Target entity.
- Target record.
- Timestamp.
- Correlation identifier.
- Causation identifier, when applicable.

Audit and Traceability owns audit persistence.

Other modules must communicate audit information through its public contract.

Audit recording must not depend on a separate asynchronous consumer when the audit record is mandatory for the consistency of the originating business operation.

## 21. Contract Versioning

Public contracts must be versioned when incompatible changes are introduced.

Changes to contracts must consider:

- Existing consumers.
- Data compatibility.
- Event compatibility.
- Migration requirements.
- Historical execution records.

Non-breaking changes may include optional fields or additional response metadata when consumers remain compatible.

Breaking changes must not be introduced without reviewing dependent modules and defining a migration strategy.

Domain events must include an event version.

## 22. Contract Testing

Each public contract must have automated tests covering:

- Valid requests.
- Invalid requests.
- Required fields.
- Response structure.
- Business errors.
- Organization isolation.
- Transaction behavior.
- Idempotency, when applicable.
- Permission enforcement.

Integration tests must verify communication between dependent modules.

Contract tests must verify that producers and consumers agree on request, response and event structures.

Tests must not depend exclusively on internal implementation details.

## 23. Module Communication Matrix

| Producer | Consumer | Contract / Mechanism |
|---|---|---|
| Identity and Access Management | Organization Management | Authentication and identity services |
| Organization Management | All business modules | Organization context and membership queries |
| Subscription Management | All business modules | Subscription and feature validation queries |
| DIAN Integration | Data Acquisition | DIAN response contracts |
| Data Acquisition | Electronic Document Processing | Document import commands / background jobs |
| Electronic Document Processing | Accounting Core | Normalized document queries and classification input |
| Accounting Core | Financial Statement Engine | Account balance and movement queries |
| Accounting Core | Variable Manager | Actual accounting data queries |
| Financial Statement Engine | Financial Modeling Engine | Financial statement data queries |
| Variable Manager | Formula Engine | Variable resolution contracts |
| Formula Engine | Financial Modeling Engine | Formula evaluation contracts |
| Dependency Engine | Financial Modeling Engine | Dependency validation and execution plans |
| Financial Modeling Engine | Model Connections Canvas | Model and execution state contracts |
| Accounting Core | Cash Flow Engine | Accounting information queries |
| Cash Flow Engine | Analytics and Dashboard Engine | Cash flow result queries |
| Financial Statement Engine | Analytics and Dashboard Engine | Financial statement result queries |
| Financial Modeling Engine | Analytics and Dashboard Engine | Model execution result queries |
| All business modules | Audit and Traceability | Audit recording contract |
| All event-producing modules | Authorized event consumers | Domain events |

This matrix defines intended communication relationships. It does not authorize direct access to another module's internal persistence implementation.

## 24. Pending Architectural Decisions

The following decisions require additional technical specification before implementing their corresponding capabilities:

1. Final public interface naming conventions.
2. Transaction management and unit-of-work implementation.
3. Transactional outbox schema and publisher implementation.
4. Event delivery, retry and dead-letter policies.
5. Background job orchestration.
6. Shared kernel boundaries.
7. Contract and event versioning strategy.
8. Idempotency key persistence.
9. Cross-module integration testing strategy.
10. Read model and query optimization strategy.
11. Event consumer registration and lifecycle.
12. Long-running workflow and compensation strategy.

## 25. Related Documents

- General Architecture
- Functional Architecture
- Entity Relationship Model
- Data Dictionary
- Relationship Matrix
- Business Model and Multi-Tenancy
- Security and Multi-Tenancy Architecture
- Technical Roadmap
- Architecture Decision Records

---

**End of Document**