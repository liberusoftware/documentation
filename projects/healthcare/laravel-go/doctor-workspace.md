# Liberu Health Laravel Go: Liberu Doctor Clinician Workspace

- **Go Module:** `github.com/liberusoftware/module-healthcare-doctor-workspace-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/doctor-workspace.md) · [API](../api/doctor-workspace.md) · [Inertia React](../react/doctor-workspace.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `clinician_worklists, task_queues, result_acknowledgements, clinical_inbox_items`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-doctor-workspace-react-inertia`, plus optional `/api/v1/doctor-workspace` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Persistent active-patient context guard; track acknowledgement of abnormal/critical results.
