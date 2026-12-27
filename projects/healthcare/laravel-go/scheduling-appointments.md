# Liberu Health Laravel Go: Scheduling & Appointments

- **Go Module:** `github.com/liberusoftware/module-healthcare-scheduling-appointments-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/scheduling-appointments.md) · [API](../api/scheduling-appointments.md) · [Inertia React](../react/scheduling-appointments.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `schedules, slots, appointments, appointment_participants, attendance_events`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-scheduling-appointments-react-inertia`, plus optional `/api/v1/clinical/appointments` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Prevent double-booking via optimistic concurrency; confirm patient identity on check-in and arrival.
