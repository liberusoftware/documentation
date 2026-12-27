# Liberu Health Laravel + Inertia 3 + React 19.2: Terminology & Code Systems

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/terminology-services.md) · [Core](../core/terminology-services.md) · [API](../api/terminology-services.md)

## Presentation & Boundary Contract
- **Scope:** Versioned clinical terminologies (SNOMED CT, dm+d, ICD-10, OPCS-4, LOINC, UCUM), value sets, and concept mappings.
- **Entities / API:** Consumes `/api/v1/healthcare/terminology` (FHIR: `CodeSystem, ValueSet, ConceptMap`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Pin terminology release versions per record; preserve original code, system version, and display text.
