# Liberu Health Laravel Inertia 3 + React 19.2: Liberu Health ERP (Finance, Workforce & Assets)

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/health-erp-operations.md) · [Core](../core/health-erp-operations.md) · [API](../api/health-erp-operations.md)

## Inertia 3 + React 19.2 Specification
- **Pages & Props:** Consume server-allowlisted Inertia props (`snake_case` DTOs) for `health_invoices, insurer_claims, purchase_orders, rota_assignments, medical_assets, contracts`; never duplicate clinical logic, ABAC, or tenant checks on the client.
- **Forms & Concurrency:** Inertia `useForm` / React 19.2 hooks with `Idempotency-Key`, inline `422` validation, and `409`/`412` stale-state conflict recovery banners.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA keyboard/ARIA support, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** Reuse Liberu Accounting/ERP contracts; segregate financial billing from clinical record mutation; full auditability.
