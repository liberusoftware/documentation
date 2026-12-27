# Liberu Health Laravel Go: Consent, Legal Basis & Disclosure

- **Go Module:** `github.com/liberusoftware/module-healthcare-consent-governance-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/consent-governance.md) · [API](../api/consent-governance.md) · [Inertia React](../react/consent-governance.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `consent_records, consent_provisions, legal_bases, disclosure_logs, erasure_requests`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-consent-governance-react-inertia`, plus optional `/api/v1/healthcare/consent` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Separate consent from statutory/care legal basis; enforce confidentiality flags across APIs, exports, and search.
