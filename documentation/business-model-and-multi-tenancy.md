# FLUFF - Business Model and Multi-Tenancy Architecture

## 1. Business Model

FLUFF operates under a B2B SaaS model designed for
accounting and financial management.

The platform supports two primary customer categories:

- Companies.
- Accounting firms.

Both categories can independently contract and pay
for FLUFF.

Each organization manages its own workspace and
controls access to its information.

## 2. Organizational Structure

The Organizations entity represents legal entities
registered on the platform.

Initial organization types:

- company
- accounting_firm

The organization type determines the initial business
context and available administrative capabilities.

Accounting firms are registered as independent
organizations within FLUFF.

## 3. Users and Memberships

Users represent individual people accessing FLUFF.

A user can belong to multiple organizations through
the Organization Members relationship.

Each membership defines the user's role and permissions
within a specific organization.

A user may have different roles and permissions
in different organizations.

Organizations are responsible for authorizing access
to their respective workspaces.

## 4. Access to Client Organizations

Organizations grant access directly to individual users.

An accounting firm does not automatically receive access
to a client's accounting information.

Instead, the client organization authorizes specific
users who may be associated with an accounting firm.

The access model follows these rules:

- Each user accesses FLUFF through a personal account.
- Each organization independently authorizes users.
- Permissions are assigned within each organization.
- A user can access multiple authorized organizations.
- An organization can revoke access at any time.
- Revoking access does not delete accounting records.

No dedicated Accounting Engagements entity is required.

## 5. Subscription Model

Subscriptions belong to the organization that contracts
and pays for FLUFF.

Each organization manages its own subscription.

An organization may be either a company or an
accounting firm.

Subscription ownership is independent of the users
authorized to access an organization.

Subscription plans may define:

- Available platform features.
- Number of authorized users.
- Storage limits.
- Financial modeling capabilities.
- Integration capabilities.

Commercial subscription rules will be defined
within the subscription module.

## 6. Data Ownership and Isolation

Each organization retains ownership and control of
its accounting records and financial information.

All accounting records must remain associated with
their corresponding organization.

Users may only access information belonging to
organizations for which they have authorization.

Access to one organization must not automatically
grant access to another organization.

Accounting firms and their personnel do not acquire
ownership of client information.

## 7. Security and Traceability

The platform must enforce:

- Organization-level data isolation.
- Role-based access control.
- Explicit user authorization.
- Organization-specific permissions.
- User identification for relevant operations.
- Audit trails for accounting modifications.
- Access revocation through membership management.

Every relevant operation must identify:

- The user performing the operation.
- The organization in which the operation occurs.
- The operation performed.
- The date and time of the operation.

Revoking a user's access must preserve historical
records and audit information.

## 8. Architectural Entities

Initial conceptual entities:

- users
- organizations
- organization_members
- roles
- permissions
- role_permissions
- subscriptions
- plans

The final structure, fields, constraints and
relationships of these entities will be defined
in the FLUFF Data Model.

## 9. Future Considerations

The architecture must accommodate:

- Users managing multiple organizations.
- Organizations changing accounting personnel.
- Accounting firms serving multiple clients through
  individually authorized users.
- Advanced role and permission configurations.
- Delegated organization administration.
- Commercial subscription management.
- Organization access history.

These capabilities must preserve data ownership
and organization-level isolation.

## 10. Implementation Scope

FLUFF is designed as a comprehensive, multi-tenant
accounting and financial management platform.

The architecture supports companies and accounting
firms as independent customers.

The complete functional scope includes accounting
management, electronic document acquisition,
financial statements, financial modeling,
analytics and organizational administration.

Implementation will follow progressive technical
stages without reducing the intended product scope.

Commercial billing integrations may be implemented
in a later technical stage.