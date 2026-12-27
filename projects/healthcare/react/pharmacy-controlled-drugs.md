# Liberu Health Laravel + Inertia 3 + React 19.2: Pharmacy Stock, Batches & Controlled Drugs

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/pharmacy-controlled-drugs.md) · [Core](../core/pharmacy-controlled-drugs.md) · [API](../api/pharmacy-controlled-drugs.md)

## Presentation & Boundary Contract
- **Scope:** Pharmacy inventory, batch/expiry traceability, controlled-drug registers, balance reconciliation, and cold-chain logs.
- **Entities / API:** Consumes `/api/v1/pharmacy/inventory` (FHIR: `MedicationKnowledge, SupplyDelivery`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Append-only controlled-drug register with dual-witness balance checks; block dispensing of expired or recalled batches.
