# Liberu Health Next.js + React: Pharmacy Dispensing & Clinical Screening

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/pharmacy-dispensing.md) · [Core](../core/pharmacy-dispensing.md) · [API](../api/pharmacy-dispensing.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/api/v1/pharmacy/dispensing` (`MedicationDispense, Task`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** Never auto-substitute outside approved policy; enforce pharmacist clinical/legal check gate before release.
