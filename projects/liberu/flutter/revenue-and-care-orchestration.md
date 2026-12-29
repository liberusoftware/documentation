# Liberu: Revenue and Care Orchestration Flutter + Dart

**Existing cross-project implementations:** the [platform reuse guide](../REUSE.md) identifies the observed prefixed/unprefixed package families, namespaces, tables and adoption constraints. This scope is their composition/design home; it does not require a third independent implementation.

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#revenue-and-care-orchestration). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Package:** `module-liberu-revenue-and-care-orchestration-flutter`

Implement the staff daily queue, health detail, guarded click-to-call, recovery request, push alert, and AI approval flows over the [API](../api/revenue-and-care-orchestration.md). Use sound DTOs, secure platform storage, no sensitive offline cache, explicit loading/queued/conflict states, idempotent mutations, deep links, dynamic text, semantics, RTL, and rotation support.

<!-- layer-implementation-plan:start -->
## Structured Flutter mobile, Dart mobile, and Dart desktop implementation plan

**Matching domain module:** `revenue-and-care-orchestration`

This specification governs the shared Flutter/Dart capability design and the three independent native presentation hosts and module skeletons that consume [`project-liberu-official-laravel-api`](https://github.com/liberusoftware/project-liberu-official-laravel-api).

| Target surface | Host application skeleton | Capability module skeleton | Wayfinder & implementation runbook |
| --- | --- | --- | --- |
| Flutter mobile (`iOS` / `Android`) | [`project-liberu-official-mobile-flutter`](https://github.com/liberusoftware/project-liberu-official-mobile-flutter) | [`module-planned-liberu-revenue-and-care-orchestration-40451d50-flutter`](https://github.com/liberusoftware/module-planned-liberu-revenue-and-care-orchestration-40451d50-flutter) (`module_planned_liberu_revenue_and_care_orchestration_40451d50_flutter`) | [mobile-flutter.md](../../wayfinders/mobile-flutter.md) · [FLUTTER.md](../../../guides/presentation/FLUTTER.md) · [catalog](../../../modules/skeletons/mobile-flutter.md) |
| Dart mobile (`iOS` / `Android`) | [`project-liberu-official-dart-mobile`](https://github.com/liberusoftware/project-liberu-official-dart-mobile) | [`module-planned-liberu-revenue-and-care-orchestration-40451d50-dart-mobile`](https://github.com/liberusoftware/module-planned-liberu-revenue-and-care-orchestration-40451d50-dart-mobile) (`module_planned_liberu_revenue_and_care_orchestration_40451d50_dart_mobile`) | [dart-mobile.md](../../wayfinders/dart-mobile.md) · [DART.md](../../../guides/presentation/DART.md) · [catalog](../../../modules/skeletons/dart-mobile.md) |
| Dart desktop (`Linux` / `macOS` / `Windows`) | [`project-liberu-official-dart-desktop`](https://github.com/liberusoftware/project-liberu-official-dart-desktop) | [`module-planned-liberu-revenue-and-care-orchestration-40451d50-dart-desktop`](https://github.com/liberusoftware/module-planned-liberu-revenue-and-care-orchestration-40451d50-dart-desktop) (`module_planned_liberu_revenue_and_care_orchestration_40451d50_dart_desktop`) | [dart-desktop.md](../../wayfinders/dart-desktop.md) · [DART.md](../../../guides/presentation/DART.md) · [catalog](../../../modules/skeletons/dart-desktop.md) |
| Shared product API backend | [`project-liberu-official-laravel-api`](https://github.com/liberusoftware/project-liberu-official-laravel-api) (or `/api/v1` parity on `project-liberu-official-laravel-go` / `project-liberu-official-laravel-rust`) | [API plan](../api/revenue-and-care-orchestration.md) · [Core plan](../core/revenue-and-care-orchestration.md) | [LARAVEL-API-BACKENDS.md](../../../guides/LARAVEL-API-BACKENDS.md) · [Laravel Go](../../../standards/LARAVEL-GO.md) · [Laravel Rust](../../../standards/LARAVEL-RUST.md) |

### Declared capability scope

Feature names are scope labels. Map them to actual adapter surfaces only when a matching action, query, DTO or UI source is verified.
- **Customer health constellation**
- **Revenue-aware service recovery**
- **Contact-protection ledger**
- **Cross-brand consent and quiet-hour evaluation**
- **Approval-gated AI recommendations**
- **Mobile-ready daily queues**

### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.
<!-- layer-implementation-plan:end -->
