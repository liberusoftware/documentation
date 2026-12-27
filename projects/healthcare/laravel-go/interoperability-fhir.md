# Liberu Health Laravel Go: Interoperability (FHIR R4, HL7 v2, DICOM)

- **Go Module:** `github.com/liberusoftware/module-healthcare-interoperability-fhir-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/interoperability-fhir.md) · [API](../api/interoperability-fhir.md) · [Inertia React](../react/interoperability-fhir.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `fhir_mappings, hl7_messages, hl7_acks, dicom_studies, integration_dead_letters`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-interoperability-fhir-react-inertia`, plus optional `/fhir/R4 & /api/v1/healthcare/interoperability` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Pin UK Core profiles; store imaging binaries in PACS/VNA; idempotent message ingestion with dead-letter reconciliation.
