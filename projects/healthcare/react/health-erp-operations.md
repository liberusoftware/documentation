# Liberu Health Laravel + Inertia 3 + React 19.2: Liberu Health ERP (Finance, Workforce & Assets)

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/health-erp-operations.md) · [Core](../core/health-erp-operations.md) · [API](../api/health-erp-operations.md)

## Presentation & Boundary Contract
- **Scope:** Healthcare billing/insurer claims, procurement, workforce/rota interfaces, medical-device assets, contracts, and reporting.
- **Entities / API:** Consumes `/api/v1/health-erp` (FHIR: `Claim, Coverage, Device, Account`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Reuse Liberu Accounting/ERP contracts; segregate financial billing from clinical record mutation; full auditability.
