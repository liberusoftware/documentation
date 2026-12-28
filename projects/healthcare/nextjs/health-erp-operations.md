# Liberu Health Next.js + React: Liberu Health ERP (Finance, Workforce & Assets)

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/health-erp-operations.md) · [Core](../core/health-erp-operations.md) · [API](../api/health-erp-operations.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/api/v1/health-erp` (`Claim, Coverage, Device, Account`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** Reuse Liberu Accounting/ERP contracts; segregate financial billing from clinical record mutation; full auditability.
