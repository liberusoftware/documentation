# Liberu Health Laravel + Inertia 3 + React 19.2: Laboratory Analytics, QC & Result Escalation

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/laboratory-analytics-results.md) · [Core](../core/laboratory-analytics-results.md) · [API](../api/laboratory-analytics-results.md)

## Presentation & Boundary Contract
- **Scope:** Analytical worklists, instrument interfaces, quality control, result validation, critical-result escalation, and reports.
- **Entities / API:** Consumes `/api/v1/laboratory/results` (FHIR: `DiagnosticReport, Observation`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.
