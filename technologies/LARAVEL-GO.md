# Laravel Go technology reference

Laravel Go is Liberu's full-stack Go runtime for modular applications, combining an idiomatic `net/http` / Chi backend with Liberu's existing **Inertia 3** React 19.2 or Vue 3 frontend architecture.

## Typical module boundary

```text
net/http / Chi router + middleware (RequestID, Session, CSRF, TeamContext, Inertia)
        ↓
Policy interface + context-aware application action/query
        ↓
github.com/liberusoftware/module-{capability}-laravel-go
        ↓
pgx/sqlc persistence, embedded migrations, transactional outbox, worker queue
        ↓
Inertia 3 JSON/HTML response -> Reused @liberusoftware/module-*-{react|vue}-inertia UI
```

## Inertia handler example

```go
func (h *RecordHandler) Index(w http.ResponseWriter, r *http.Request) {
    tc, ok := tenancy.FromContext(r.Context())
    if !ok {
        h.problems.Write(w, r, problems.Forbidden("missing team context"))
        return
    }

    page, err := h.listRecords.Execute(r.Context(), tc.Actor, tc.TeamID, queries.DefaultCursor())
    if err != nil {
        h.problems.WriteError(w, r, err)
        return
    }

    h.inertia.Render(w, r, "Records/Index", map[string]any{
        "records":  page.Items,
        "storeUrl": "/records",
    })
}
```

Keep handlers thin, propagate trusted `TeamContext` through `context.Context`, authorize via domain policies before touching `team_id`-scoped storage, return only allowlisted DTO structs as Inertia props, and reuse the exact React/Vue page contracts and Vite build from [Inertia](INERTIA.md).

Official references: [Go documentation](https://go.dev/doc/), [Effective Go](https://go.dev/doc/effective_go), [Go Modules Reference](https://go.dev/ref/mod), [net/http](https://pkg.go.dev/net/http), [pgx](https://pkg.go.dev/github.com/jackc/pgx/v5), and [Inertia 3](https://inertiajs.com/docs/v3/getting-started). Related local guides: [Laravel Go standard](../standards/LARAVEL-GO.md), [Laravel Go runbook](../guides/presentation/LARAVEL-GO.md), [Inertia standard](../standards/INERTIA.md), [API architecture](../architecture/API.md), and [wayfinder spec](../projects/wayfinders/laravel-go.md).
