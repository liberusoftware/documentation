# Liberu Health Laravel + Inertia 3 + React 19.2: Practitioner Registry & Registrations

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/practitioner-registry.md) · [Core](../core/practitioner-registry.md) · [API](../api/practitioner-registry.md)

## Presentation & Boundary Contract
- **Scope:** Clinician profiles, professional registrations (GMC, NMC, GPhC, HCPC), qualifications, specialties, and site affiliations.
- **Entities / API:** Consumes `/api/v1/healthcare/practitioners` (FHIR: `Practitioner, PractitionerRole`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Verify active registration and prescribing authority server-side before allowing clinical sign-off or prescribing.
