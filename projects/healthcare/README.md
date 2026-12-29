# Liberu Health

Liberu Health is Liberu Software's modular healthcare and pharmaceutical enterprise platform. It uses a shared healthcare foundation with independently deployable product experiences, beginning with **Liberu Clinical**.

## Product family
- **Liberu Clinical** — patient records, consultations, appointments, diagnoses, observations, allergies, medication history, prescriptions, investigations, referrals, care plans and clinical documents.
- **Liberu Hospital** — admissions, patient administration, wards, beds, transfers, theatres, emergency care, nursing workflows, discharge and hospital operations.
- **Liberu Pharmacy** — prescriptions, clinical/legal checks, dispensing, stock, procurement, controlled-drug governance, reconciliation and patient counselling.
- **Liberu Pharma** — medicinal product data, formulations, manufacturing, batch genealogy, quality, regulatory affairs, pharmacovigilance, distribution and cold chain.
- **Liberu Laboratory** — orders, specimens, accessioning, workflows, quality controls, results, authorisation and reporting.
- **Liberu Patient** — patient-facing records, appointments, communications, consent, care plans and approved self-service.
- **Liberu Doctor** — clinician workspace, consultations, task queues, prescribing workflows, results and referrals.
- **Liberu Health ERP** — finance, procurement, workforce, assets, inventory, contracts, reporting and governance.

## Start here
1. [Product and functional scope](HEALTHCARE.md)
2. [Platform architecture and domain boundaries](ARCHITECTURE.md)\n3. [Independent module technical specifications](MODULE-SPECIFICATIONS.md)
4. [Technology implementation specifications](TECHNOLOGY-IMPLEMENTATION.md)
5. [Clinical safety, security and UK regulatory approach](SAFETY-AND-REGULATORY.md)
6. [Implementation roadmap and release gates](IMPLEMENTATION-PLAN.md)
7. [Repository and technology-host plan](REPOSITORIES.md)
8. [Development and assurance guide](DEVELOPMENT.md)
9. [Module and technology specification map](SOURCE-MAPPING.md)

### Module & technology specification directories
- [Features](features/README.md) · [Core domain](core/README.md) · [API & FHIR](api/README.md) · [Filament 5](filament/README.md) · [Livewire 4](livewire/README.md) · [Inertia React](react/README.md) · [Inertia Vue](vue/README.md) · [Laravel Rust](laravel-rust/README.md) · [Laravel Go](laravel-go/README.md) · [Next.js](nextjs/README.md) · [Nuxt 4](nuxt/README.md) · [React Native](react-native/README.md) · [Flutter & Dart](flutter/README.md)

## Delivery decisions
| Decision | Baseline |
| --- | --- |
| Product strategy | Shared healthcare platform, independently deployable products |
| First product | Liberu Clinical |
| Initial market | UK-first, international-ready architecture |
| Deployment | SaaS, dedicated cloud, private cloud and customer-controlled/on-premises |
| Initial architecture | Modular monolith with strict package and service boundaries |
| Backend options | Laravel/PHP, Rust and Go |
| Web experiences | Filament, Livewire, React/Inertia, Vue/Inertia, Next.js and Nuxt |
| Mobile and desktop | React Native/Expo, Flutter and Dart |
| Interoperability | FHIR R4 with applicable UK Core profiles, HL7 v2 and DICOM boundaries |
| Data store | PostgreSQL as preferred transactional database |

## Status
This is an implementation blueprint, not evidence that the platform is implemented, clinically safe for deployment, certified or compliant. Intended purpose, clinical workflows, medical-device status, integrations and deployment require their own assurance.
