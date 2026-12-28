# Liberu Health Next.js + React: Hospital ADT, Wards & Bed Management

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/hospital-adt.md) · [Core](../core/hospital-adt.md) · [API](../api/hospital-adt.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/api/v1/hospital/adt` (`Encounter (inpatient), Location (ward/bed)`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.
