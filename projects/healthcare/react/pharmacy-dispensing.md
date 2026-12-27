# Liberu Health Laravel + Inertia 3 + React 19.2: Pharmacy Dispensing & Clinical Screening

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/pharmacy-dispensing.md) · [Core](../core/pharmacy-dispensing.md) · [API](../api/pharmacy-dispensing.md)

## Presentation & Boundary Contract
- **Scope:** Prescription intake, patient/prescriber verification, clinical/legal checks, dispensing, substitution, and counselling.
- **Entities / API:** Consumes `/api/v1/pharmacy/dispensing` (FHIR: `MedicationDispense, Task`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Never auto-substitute outside approved policy; enforce pharmacist clinical/legal check gate before release.
