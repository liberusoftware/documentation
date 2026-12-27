# Liberu Health Laravel Rust: Encounters, Notes, Diagnoses & Referrals

- **Crate / Repository:** `module-healthcare-clinical-encounters-laravel-rust` (`liberu-healthcare-clinical-encounters`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/clinical-encounters.md) · [API](../api/clinical-encounters.md) · [Inertia React](../react/clinical-encounters.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `encounters, clinical_notes, note_versions, diagnoses, care_plans, referrals` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-clinical-encounters-react-inertia`, plus optional `/api/v1/clinical/encounters` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.
