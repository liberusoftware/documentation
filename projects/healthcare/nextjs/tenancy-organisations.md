# Liberu Health Next.js + React: Tenancy, Organisations & Locations

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/tenancy-organisations.md) · [Core](../core/tenancy-organisations.md) · [API](../api/tenancy-organisations.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/api/v1/healthcare/organisations` (`Organization, Location, CareTeam`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.
