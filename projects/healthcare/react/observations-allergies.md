# Liberu Health Laravel + Inertia 3 + React 19.2: Observations, Vitals, Allergies & Procedures

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/observations-allergies.md) · [Core](../core/observations-allergies.md) · [API](../api/observations-allergies.md)

## Presentation & Boundary Contract
- **Scope:** Vital signs, clinical observations with UCUM units, allergies/adverse reactions, intolerances, and clinical procedures.
- **Entities / API:** Consumes `/api/v1/clinical/observations` (FHIR: `Observation, AllergyIntolerance, Procedure`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Enforce UCUM units and reference ranges; highlight active severe allergies persistently across prescribing and clinical views.
