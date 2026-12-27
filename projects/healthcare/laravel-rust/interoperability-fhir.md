# Liberu Health Laravel Rust: Interoperability (FHIR R4, HL7 v2, DICOM)

- **Crate / Repository:** `module-healthcare-interoperability-fhir-laravel-rust` (`liberu-healthcare-interoperability-fhir`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/interoperability-fhir.md) · [API](../api/interoperability-fhir.md) · [Inertia React](../react/interoperability-fhir.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `fhir_mappings, hl7_messages, hl7_acks, dicom_studies, integration_dead_letters` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-interoperability-fhir-react-inertia`, plus optional `/fhir/R4 & /api/v1/healthcare/interoperability` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Pin UK Core profiles; store imaging binaries in PACS/VNA; idempotent message ingestion with dead-letter reconciliation.
