# FLUFF — General Architecture

**Version:** 1.0.0  
**Status:** Draft  
**Project:** FLUFF  
**Architecture:** Modular Monolith

---

## 1. Purpose

This document defines the general technological architecture of FLUFF, including its core components, technology stack, architectural principles, module organization and infrastructure.

It establishes the technical foundation for the development of the complete platform.

## 2. System Overview

FLUFF is a multi-tenant SaaS platform designed for accounting management, electronic document acquisition, financial analysis and financial modeling.

The platform enables organizations to centralize accounting information and transform it into structured financial intelligence.

Its main capabilities include:

- Electronic invoice acquisition and processing.
- Accounting classification.
- Double-entry bookkeeping.
- Financial statement generation.
- Financial modeling.
- Financial projections.
- Variable and formula management.
- Visual model connections.
- Cash flow analysis.
- Dashboards and analytics.
- Organization and user management.

## 3. Architectural Style

FLUFF will initially follow a Modular Monolith architecture.

The backend will be deployed as a unified application composed of independent functional modules.

Each module will have clearly defined responsibilities, internal components and communication contracts.

The architecture must support future scalability without requiring premature adoption of microservices.

### 3.1 Architectural objectives

- Separation of responsibilities.
- Maintainability.
- Modularity.
- Scalability.
- Data consistency.
- Traceability.
- Testability.
- Extensibility.
- Organization-level data isolation.

### 3.2 Modular Monolith

Modules will operate within the same backend application but maintain logical boundaries.

Business logic must not be duplicated across modules.

Communication between modules must occur through explicitly defined interfaces and services.

## 4. High-Level Architecture

The system will be organized into the following layers:

- Presentation Layer.
- Application Layer.
- Domain Layer.
- Infrastructure Layer.
- Persistence Layer.
- External Integration Layer.

### 4.1 Presentation Layer

Responsible for the user interface and interaction with the platform.

Technologies:

- React.
- TypeScript.
- Tailwind CSS.
- React Flow.
- Apache ECharts.
- TanStack Table.

### 4.2 Application Layer

Responsible for coordinating business operations and application use cases.

Responsibilities include:

- Request processing.
- Use case orchestration.
- Data validation.
- Coordination between modules.
- Transaction management.

### 4.3 Domain Layer

Contains the core business logic of FLUFF.

Responsibilities include:

- Accounting rules.
- Financial calculations.
- Business entities.
- Domain validation.
- Financial model execution.
- Dependency management.

Domain logic should remain independent of the user interface and external infrastructure.

### 4.4 Infrastructure Layer

Provides technical services required by the application.

Responsibilities include:

- Database connectivity.
- File storage.
- Background processing.
- External service communication.
- Application configuration.
- Logging and monitoring.

### 4.5 Persistence Layer

Responsible for the permanent storage and retrieval of application data.

PostgreSQL will serve as the primary relational database.

SQLAlchemy will provide object-relational mapping.

Alembic will manage database schema migrations.

### 4.6 External Integration Layer

Responsible for communication with external platforms and services.

Initial integrations will focus on:

- DIAN electronic invoicing services.
- SOAP web services.
- Electronic invoice XML documents.
- UBL document structures.

External integrations must remain separated from the core accounting domain.

## 5. Technology Stack

### 5.1 Backend

| Technology | Responsibility |
|---|---|
| Python | Backend programming language |
| FastAPI | API framework |
| Pydantic | Data validation and serialization |
| Pydantic Settings | Application configuration |
| SQLAlchemy | Object-relational mapping |
| Psycopg | PostgreSQL database driver |
| Alembic | Database migrations |
| lxml | XML document processing |
| Uvicorn | ASGI application server |

### 5.2 Frontend

| Technology | Responsibility |
|---|---|
| React | User interface |
| TypeScript | Typed frontend development |
| Tailwind CSS | Interface styling |
| React Flow | Visual financial modeling |
| Apache ECharts | Financial visualization |
| TanStack Table | Tabular data management |

### 5.3 Database

| Technology | Responsibility |
|---|---|
| PostgreSQL | Primary relational database |
| SQLAlchemy | Persistence abstraction |
| Alembic | Schema version control |

### 5.4 Supporting Infrastructure

The architecture will accommodate the following technologies as implementation requirements emerge:

- Docker for application containerization.
- Redis for caching and background processing support.
- Celery for asynchronous task execution.
- S3-compatible object storage for document storage.

These components are part of the planned architecture but are not required to be deployed simultaneously.

## 6. Functional Modules

The backend will be organized into the following functional modules:

| Module | Responsibility |
|---|---|
| Identity and Organizations | Users, organizations and memberships |
| Administration | Platform and organization administration |
| Data Acquisition | External document acquisition |
| DIAN Integration | DIAN services and electronic document processing |
| Accounting Core | Accounting records and double-entry bookkeeping |
| Financial Statements | Financial report generation |
| Financial Modeling | Financial model management |
| Variable Manager | Financial variable management |
| Formula Engine | Formula evaluation and calculations |
| Dependency Engine | Dependency validation and execution |
| Model Connections | Visual model connections |
| Cash Flow Engine | Cash flow calculations |
| Analytics | Dashboards and financial analysis |
| Subscriptions | Commercial plans and subscriptions |

The detailed responsibilities of each module will be defined in the Functional Architecture document.

## 7. Data Architecture

FLUFF will use a relational data architecture.

Each organization will maintain ownership of its accounting and financial information.

Business records must be associated with the organization to which they belong.

The architecture must distinguish between:

- Users.
- Organizations.
- Organization memberships.
- Accounting records.
- Electronic documents.
- Financial models.
- Financial variables.
- Calculated results.
- Audit records.

Original electronic documents must remain distinguishable from normalized data and generated accounting records.

## 8. Financial Calculation Architecture

The financial modeling subsystem will use a dependency-based execution architecture.

Financial models may consume variables generated by other models.

Dependencies will be represented internally as a Directed Acyclic Graph (DAG).

The calculation engine will be responsible for:

- Dependency identification.
- Dependency validation.
- Cycle detection.
- Execution ordering.
- Formula evaluation.
- Result generation.

The visual representation of model connections will be implemented through React Flow.

The visual canvas must not contain the authoritative business calculation logic.

Calculations must be executed and validated by the backend.

## 9. Multi-Tenant Architecture

FLUFF will operate as a multi-tenant platform.

Each organization represents an independent workspace.

Users may have access to multiple organizations through individual memberships.

Permissions must be evaluated within the context of the selected organization.

Accounting firms may use their own organization accounts and access client organizations through individually authorized users.

Access to one organization must not automatically grant access to another.

The detailed multi-tenancy model will be defined in the Security and Multi-Tenancy Architecture document.

## 10. External Integrations

External integrations will be implemented through dedicated adapters.

The internal accounting domain must not depend directly on the structure of external service responses.

External data must be validated and normalized before entering the accounting domain.

### 10.1 DIAN Integration

The DIAN integration will support the acquisition and processing of electronic accounting documents.

The integration architecture must distinguish between:

- External service communication.
- XML document acquisition.
- Document validation.
- Data extraction.
- Data normalization.
- Accounting processing.

The availability and capabilities of individual DIAN services must be verified before implementation.

## 11. Application Structure

The proposed backend structure is:

```text
backend/
├── app/
│   ├── core/
│   ├── database/
│   ├── modules/
│   │   ├── identity/
│   │   ├── organizations/
│   │   ├── accounting/
│   │   ├── dian/
│   │   ├── financial_statements/
│   │   ├── financial_modeling/
│   │   ├── variables/
│   │   ├── formulas/
│   │   ├── dependencies/
│   │   ├── cash_flow/
│   │   ├── analytics/
│   │   └── subscriptions/
│   └── main.py
├── tests/
├── alembic/
└── requirements.txt
```

The proposed frontend structure is:

```text
frontend/
├── src/
│   ├── components/
│   ├── features/
│   ├── layouts/
│   ├── pages/
│   ├── services/
│   ├── hooks/
│   ├── types/
│   └── utils/
└── public/
```

These structures represent the architectural target and will be implemented progressively.

## 12. API Architecture

The backend will expose application functionality through a versioned HTTP API.

The API will serve as the primary communication interface between the frontend and backend.

Proposed base path:

```text
/api/v1/
```

API endpoints must follow consistent conventions for:

- Resource naming.
- Request validation.
- Response structures.
- Error handling.
- Pagination.
- Filtering.
- Organization context.
- API versioning.

## 13. Background Processing

Long-running operations should be executed through background workers when appropriate.

Potential background operations include:

- Electronic document processing.
- Bulk invoice imports.
- Financial model recalculation.
- Large financial report generation.
- External service synchronization.

Celery and Redis are the planned technologies for background processing.

## 14. Document Storage

Structured business data will be stored in PostgreSQL.

Original electronic documents and other large files may be stored in S3-compatible object storage.

The database will maintain references and metadata associated with stored files.

Document storage must preserve organizational ownership and traceability.

## 15. Auditability and Traceability

Relevant business operations must be traceable.

The platform must preserve the relationship between:

- Source documents.
- Accounting transactions.
- Financial records.
- Users responsible for operations.
- Organizations.
- Operation timestamps.

Confirmed accounting records must not be silently overwritten.

Accounting corrections must follow the corresponding business rules.

## 16. Testing Architecture

The platform will incorporate automated testing throughout development.

Testing categories include:

- Unit tests.
- Integration tests.
- API tests.
- Accounting validation tests.
- Financial calculation tests.
- Organization isolation tests.
- End-to-end tests.

Accounting and financial calculations must receive particular attention due to their impact on the reliability of the platform.

## 17. Deployment Architecture

The initial deployment architecture will consist of:

- Frontend application.
- Backend application.
- PostgreSQL database.
- Supporting infrastructure as required.

Docker will be used to standardize application environments.

Development, testing and production environments must maintain independent configurations and data.

## 18. Architectural Principles

All FLUFF components must follow these principles:

1. Separation of responsibilities.
2. Explicit module boundaries.
3. Single source of truth for business data.
4. Organization-level data isolation.
5. Consistent accounting rules.
6. Reproducible financial calculations.
7. Traceability of relevant operations.
8. Controlled external dependencies.
9. Automated validation and testing.
10. Progressive infrastructure scalability.

## 19. Implementation Strategy

FLUFF will be developed as a complete accounting and financial management platform.

Implementation will follow progressive technical stages based on architectural dependencies.

Each stage must preserve the complete intended product scope.

The implementation sequence will be defined in the Technical Roadmap.

## 20. Related Architecture Documents

- Functional Architecture.
- Entity Relationship Model.
- Data Dictionary.
- Relationship and Cardinality Matrix.
- Security and Multi-Tenancy Architecture.
- Module Communication Contracts.
- Technical Implementation Roadmap.
- Architecture Decision Records.

---

**End of document.**