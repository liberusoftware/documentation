# Liberu Health Laravel Rust: Clinical Documents & Attachments

- **Crate / Repository:** `module-healthcare-clinical-documents-laravel-rust` (`liberu-healthcare-clinical-documents`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/clinical-documents.md) · [API](../api/clinical-documents.md) · [Inertia React](../react/clinical-documents.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `clinical_documents, document_versions, document_templates, attachment_metadata` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-clinical-documents-react-inertia`, plus optional `/api/v1/healthcare/documents` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Encrypted object storage; virus/MIME scanning on upload; signed-document immutability and access-controlled downloads.
