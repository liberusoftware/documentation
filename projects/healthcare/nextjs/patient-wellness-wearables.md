# Liberu Health Next.js + React: Patient Wellness, Heart Rate & Wearable Telemetry

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/patient-wellness-wearables.md) · [Core](../core/patient-wellness-wearables.md) · [API](../api/patient-wellness-wearables.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/api/v1/patient/wellness` (`Observation (heart-rate, exercise-session, vital-signs), Device, CarePlan`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.
