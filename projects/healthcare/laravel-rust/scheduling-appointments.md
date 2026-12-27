# Liberu Health Laravel Rust: Scheduling & Appointments

- **Crate / Repository:** `module-healthcare-scheduling-appointments-laravel-rust` (`liberu-healthcare-scheduling-appointments`)
- **Host:** [`project-healthcare-laravel-rust`](https://github.com/liberusoftware/project-healthcare-laravel-rust)
- **Authoritative specs:** [Core](../core/scheduling-appointments.md) · [API](../api/scheduling-appointments.md) · [Inertia React](../react/scheduling-appointments.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- **Domain & SQLx:** Implement `schedules, slots, appointments, appointment_participants, attendance_events` migrations (`team_id` / `tenant_id` indexed first, UUIDv7/ULID PKs, `i64` minor units), domain value objects, and policy traits with zero dependency on the host binary crate.
- **Axum + Filament Rust + Inertia 3:** Expose Axum Inertia handlers (`Inertia::render` / `303`) and `filament-laravel` panel resources/actions (`src/filament/`) paired with `@liberusoftware/module-healthcare-scheduling-appointments-react-inertia`, plus optional `/api/v1/clinical/appointments` parity.
- **Verification:** `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Prevent double-booking via optimistic concurrency; confirm patient identity on check-in and arrival.
