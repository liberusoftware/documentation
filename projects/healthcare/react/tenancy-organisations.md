# Liberu Health Laravel + Inertia 3 + React 19.2: Tenancy, Organisations & Locations

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/tenancy-organisations.md) · [Core](../core/tenancy-organisations.md) · [API](../api/tenancy-organisations.md)

## Presentation & Boundary Contract
- **Scope:** Platform tenants, provider organisations, legal entities, hospital sites, clinics, departments, wards, rooms, beds, and care teams.
- **Entities / API:** Consumes `/api/v1/healthcare/organisations` (FHIR: `Organization, Location, CareTeam`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.
