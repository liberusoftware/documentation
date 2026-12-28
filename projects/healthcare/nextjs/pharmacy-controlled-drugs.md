# Liberu Health Next.js + React: Pharmacy Stock, Batches & Controlled Drugs

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/pharmacy-controlled-drugs.md) · [Core](../core/pharmacy-controlled-drugs.md) · [API](../api/pharmacy-controlled-drugs.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/api/v1/pharmacy/inventory` (`MedicationKnowledge, SupplyDelivery`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** Append-only controlled-drug register with dual-witness balance checks; block dispensing of expired or recalled batches.
