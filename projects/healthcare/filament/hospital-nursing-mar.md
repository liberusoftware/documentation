# Liberu Health Laravel + Filament 5: Nursing Observations & eMAR

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/hospital-nursing-mar.md) · [Core](../core/hospital-nursing-mar.md) · [API](../api/hospital-nursing-mar.md)

## Presentation & Boundary Contract
- **Scope:** Inpatient nursing observations (NEWS2), care rounding, and electronic Medication Administration Record (eMAR).
- **Entities / API:** Consumes `/api/v1/hospital/nursing` (FHIR: `Observation, MedicationAdministration`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Closed-loop patient + medication barcode/dual-ID verification; explicit witness/co-signature for high-risk administrations.
