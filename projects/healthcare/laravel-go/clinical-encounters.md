# Liberu Health Laravel Go: Encounters, Notes, Diagnoses & Referrals

- **Go Module:** `github.com/liberusoftware/module-healthcare-clinical-encounters-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/clinical-encounters.md) · [API](../api/clinical-encounters.md) · [Inertia React](../react/clinical-encounters.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `encounters, clinical_notes, note_versions, diagnoses, care_plans, referrals`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-clinical-encounters-react-inertia`, plus optional `/api/v1/clinical/encounters` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.
