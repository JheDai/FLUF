
# FLUFF - Business Model and Multi-Tenancy Architecture

## 1. Business Model

FLUFF operates under a B2B SaaS model with two primary
customer categories:

- Companies.
- Accounting firms.

Both categories can contract and pay for FLUFF independently.

## 2. Organizational Structure

The Organizations entity represents legal entities
registered on the platform.

Initial organization types:

- company
- accounting_firm

The organization type determines the initial business
context, available administrative capabilities and
subscription options.

## 3. Users and Memberships

Users represent individual people accessing FLUFF.

A user can belong to multiple organizations through
the Organization Members relationship.

Memberships define the user's role and permissions
within each organization.

## 4. Accounting Engagements

Accounting Engagements represent professional
relationships between accounting firms and their
business clients.

An engagement defines:

- Accounting firm.
- Client organization.
- Relationship status.
- Authorized access scope.
- Start and termination dates.

An accounting engagement does not transfer ownership
of the client's accounting information.

## 5. Subscription Model

Subscriptions belong to the organization that contracts
and pays for FLUFF.

A subscription may cover:

- The contracting company's own accounting workspace.
- Multiple client organizations managed by an accounting firm.

Subscription plans may define different limits and
features according to the customer category.

## 6. Data Ownership and Isolation

Each business organization retains its own accounting
records and financial information.

Accounting firms access client information through
explicitly authorized accounting engagements.

All accounting records must remain associated with
their corresponding client organization.

## 7. Security and Traceability

The platform must enforce:

- Organization-level data isolation.
- Role-based access control.
- Explicit client authorization.
- User identification for every relevant operation.
- Audit trails for accounting modifications.
- Revocation of access when an engagement terminates.

## 8. Architectural Entities

Initial entities:

- users
- organizations
- organization_members
- accounting_engagements
- subscriptions
- plans

## 9. Future Considerations

- Multiple accounting firms managing the same company.
- Companies changing accounting providers.
- Direct company subscriptions.
- Accounting firm subscriptions covering multiple clients.
- Different subscription limits and billing arrangements.
- Advanced permissions and delegated administration.

## 10. Implementation Scope

The MVP will support both company and accounting firm
customers at the data-model level.

Commercial billing integration and advanced subscription
management may be implemented in later development stages.
