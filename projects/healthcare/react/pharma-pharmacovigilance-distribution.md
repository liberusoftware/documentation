# Liberu Health Laravel + Inertia 3 + React 19.2: Pharmacovigilance, Recalls & GDP Distribution

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/pharma-pharmacovigilance-distribution.md) · [Core](../core/pharma-pharmacovigilance-distribution.md) · [API](../api/pharma-pharmacovigilance-distribution.md)

## Presentation & Boundary Contract
- **Scope:** Safety signals, adverse-event case processing, product recalls, serialisation, GDP distribution, and cold-chain monitoring.
- **Entities / API:** Consumes `/api/v1/pharma/pharmacovigilance` (FHIR: `AdverseEvent, SupplyDelivery`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Rapid batch recall propagation to pharmacy/hospital stock; tamper-evident excursion logging.
