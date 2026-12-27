# Liberu Health Laravel Go: Liberu Patient Portal & Self-Service

- **Go Module:** `github.com/liberusoftware/module-healthcare-patient-portal-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/patient-portal.md) · [API](../api/patient-portal.md) · [Inertia React](../react/patient-portal.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `portal_accounts, proxy_relationships, patient_messages, release_policies`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-patient-portal-react-inertia`, plus optional `/api/v1/patient-portal` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Strong identity proofing; respect record-release embargoes and proxy/representation boundaries; no domain logic in client.
