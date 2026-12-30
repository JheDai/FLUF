# FLUFF — Security and Multi-Tenancy Architecture

**Version:** 1.0.0  
**Status:** Draft  
**Document:** 06 — Security and Multi-Tenancy Architecture

---

## 1. Purpose

This document defines the security, access governance, data ownership and multi-tenancy requirements of the FLUFF platform.

FLUFF is designed as a multi-tenant financial and accounting SaaS platform in which each organization operates independently while allowing authorized users to participate in multiple organizations.

## 2. Architectural Principles

- Organization-level data ownership.
- Explicit user authorization.
- Least privilege.
- Separation of organizational responsibilities.
- Accountability and traceability.
- Financial data integrity.
- Privacy by design.
- Separation of subscription and authorization.
- Consistent access governance across all modules.

## 3. Multi-Tenant Architecture

### 3.1. Tenant Definition

An organization represents a tenant within FLUFF.

The initial organization types are:

- `company`
- `accounting_firm`

Each organization owns its business information and maintains its own operational context.

### 3.2. Tenant-Owned Information

The following information belongs to an organization:

- Accounting records.
- Electronic documents.
- Chart of accounts.
- Journal entries.
- Financial statements.
- Financial models.
- Variables and formulas.
- Dashboards.
- External integrations.
- Organization-specific audit records.
- Subscription information.

### 3.3. Tenant Isolation

Information belonging to one organization must not be accessible to another organization without explicit authorization.

Organization ownership must be preserved throughout the lifecycle of every business record.

Shared platform resources must be clearly distinguished from organization-owned resources.

## 4. Identity and Access Management

### 4.1. Global User Identity

Users exist independently of organizations.

A single user may participate in multiple organizations using the same identity.

### 4.2. Organization Membership

The relationship between a user and an organization is represented by `organization_members`.

A membership determines:

- The organization the user can access.
- The user's membership status.
- The roles assigned within that organization.
- The applicable permissions.

### 4.3. Multiple Organization Access

A user may have different responsibilities in different organizations.

Example:

| User | Organization | Role |
|---|---|---|
| User A | Company A | Administrator |
| User A | Company B | Accountant |
| User A | Company C | Viewer |

Permissions granted in one organization do not automatically apply to another.

## 5. Role-Based Access Control (RBAC)

### 5.1. Authorization Entities

The authorization model is composed of:

- `users`
- `organizations`
- `organization_members`
- `roles`
- `permissions`
- `role_permissions`
- `membership_roles`

### 5.2. Initial Roles

| Role | Functional responsibility |
|---|---|
| Administrator | Organization administration |
| Accountant | Accounting operations |
| Financial Analyst | Financial modeling and analysis |
| Viewer | Read-only access |

These roles represent the initial functional classification. Their exact permission assignments must be defined before implementation.

### 5.3. Permission Structure

Permissions represent individual business operations.

Examples:

- `organization.read`
- `organization.update`
- `members.manage`
- `accounting.read`
- `accounting.create`
- `accounting.post`
- `accounting.reverse`
- `documents.read`
- `documents.import`
- `statements.generate`
- `models.create`
- `models.execute`
- `dashboards.read`
- `subscriptions.manage`

### 5.4. Authorization Principles

Access must be explicitly granted.

A user's authorization must be evaluated within the organization where the operation is performed.

Administrative privileges in one organization do not imply administrative privileges across the platform.

## 6. Accounting Firm Access Model

Accounting firms do not have a privileged relationship with their clients.

Each client company grants access directly to specific user accounts.

An accountant working for an accounting firm may access multiple client organizations through independent memberships.

FLUFF will not introduce an `accounting_engagements` entity.

### 6.1. Access Revocation

A company may revoke a user's membership or modify their permissions.

Revocation must not remove accounting records, documents or historical operations previously created by that user.

## 7. Subscription Independence

Subscriptions belong to individual organizations.

Subscription management and access authorization are separate responsibilities.

A subscription determines the commercial capabilities available to an organization.

A membership determines which users can access those capabilities.

An accounting firm's subscription does not automatically cover its clients.

## 8. Accounting Integrity

### 8.1. Posted Journal Entries

Posted journal entries must not be silently modified or deleted.

Corrections must preserve the original accounting record.

### 8.2. Reversal Entries

A reversal must be represented by a new journal entry referencing the original entry through `reversed_entry_id`.

Both entries must belong to the same organization.

### 8.3. Accounting Traceability

Accounting operations must preserve:

- The responsible user.
- The organization.
- The operation date.
- The original accounting record.
- The source documents.
- The relationship between original and reversal entries.

## 9. Electronic Document Governance

Electronic documents imported from DIAN belong to the organization that acquired them.

Original XML documents must be preserved.

Document processing must maintain traceability between:

- Original electronic documents.
- Normalized document records.
- Validation results.
- Accounting classifications.
- Generated journal entries.

Document access must follow organization-level permissions.

## 10. External Integration Governance

External connections belong to a specific organization.

DIAN integration operations must execute within the corresponding organizational context.

Users must only manage external connections when explicitly authorized.

Sensitive integration information must not be exposed through ordinary business records or audit reports.

## 11. Financial Modeling Governance

Financial models belong to an organization.

Model creation, modification and execution must respect the organization's permissions.

Financial simulations must remain separate from actual accounting records.

Projected, budgeted and actual information must remain distinguishable.

Model execution must preserve the identity of the responsible user and the relevant model version.

## 12. Audit and Traceability

### 12.1. Audit Events

The `audit_events` entity records relevant business and administrative operations.

Audit information should include:

- Organization identifier.
- User identifier.
- Operation type.
- Target entity.
- Target record identifier.
- Timestamp.
- Relevant operation context.

### 12.2. Auditable Operations

The following operations require traceability:

- Membership creation and revocation.
- Role and permission changes.
- Electronic document imports.
- Journal entry posting.
- Journal entry reversal.
- Financial statement generation.
- Financial model execution.
- Subscription changes.
- External connection management.

### 12.3. Historical Integrity

Audit records must preserve historical accountability.

Removing a user's access must not remove the audit history associated with that user.

## 13. Data Lifecycle

### 13.1. Organization Ownership

Business information remains the property of the organization throughout its lifecycle.

### 13.2. Record Retention

Accounting records, electronic documents and audit records require retention policies consistent with applicable legal and regulatory requirements.

Specific retention periods must be established separately.

### 13.3. Organization Deactivation

Organization deactivation must preserve historical information according to the applicable retention policy.

Deactivation must not be treated as an automatic physical deletion of financial records.

## 14. Platform Governance

Platform administration must remain separate from ordinary organization administration.

Organization administrators manage their own organization.

Platform-level administrative responsibilities must be explicitly defined and must not be implicitly granted through organization membership.

## 15. Validation Requirements

Before production deployment, FLUFF must verify that:

- Users cannot access unauthorized organizations.
- Permissions remain independent between organizations.
- Organization membership revocation is respected.
- Financial records cannot be transferred between tenants accidentally.
- Posted journal entries retain their historical integrity.
- Audit records remain available after membership revocation.
- Subscription changes do not alter data ownership.
- Financial simulations do not modify actual accounting records.

## 16. Pending Architectural Decisions

The following decisions require additional technical specification:

1. Authentication and session architecture.
2. Organization-specific custom roles.
3. Database-level tenant isolation.
4. Sensitive information storage.
5. Audit retention and archival.
6. Organization deactivation and data export.
7. Platform administrator responsibilities.
8. External integration credential lifecycle.

These decisions must be documented before their corresponding backend implementation.

## 17. Related Documents

- General Architecture
- Functional Architecture
- Entity Relationship Model
- Data Dictionary
- Relationship Matrix
- Business Model and Multi-Tenancy
- Module Communication Contracts
- Technical Roadmap

---

**End of Document**