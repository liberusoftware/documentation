# Liberu Health Laravel + Inertia 3 + React 19.2: Pharma Product Master & Batch Genealogy

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/pharma-manufacturing-batch.md) · [Core](../core/pharma-manufacturing-batch.md) · [API](../api/pharma-manufacturing-batch.md)

## Presentation & Boundary Contract
- **Scope:** Medicinal product master data, active substances, formulations, manufacturing orders, materials, equipment, and batch genealogy.
- **Entities / API:** Consumes `/api/v1/pharma/manufacturing` (FHIR: `MedicinalProductDefinition, Ingredient`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Full forward/backward lot traceability; equipment calibration/status checks before batch execution.
