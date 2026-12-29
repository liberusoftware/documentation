# Liberu: Revenue and Care Orchestration React Native + Expo

**Existing cross-project implementations:** the [platform reuse guide](../REUSE.md) identifies the observed prefixed/unprefixed package families, namespaces, tables and adoption constraints. This scope is their composition/design home; it does not require a third independent implementation.

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#revenue-and-care-orchestration). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Package:** `module-liberu-revenue-and-care-orchestration-react-native`

Implement the staff daily queue, health detail, guarded click-to-call, recovery request, push alert, and AI approval flows over the [API](../api/revenue-and-care-orchestration.md). Use secure storage, no sensitive offline cache, typed navigation, deep links, push permission fallback, idempotent mutations, conflict-aware retry, dynamic type, screen-reader labels, RTL, and rotation support.

<!-- layer-implementation-plan:start -->
## Structured mobile feature plan, skeleton repository, and source evidence

**Matching domain module:** `revenue-and-care-orchestration`

| Delivery boundary | Repository / specification | Role in implementation |
| --- | --- | --- |
| Product React Native Expo host skeleton | [`project-liberu-official-mobile-react`](https://github.com/liberusoftware/project-liberu-official-mobile-react) | Native iOS/Android Expo Router application shell, SecureStore session provider, and EAS build config ([template](https://github.com/liberusoftware/project-boilerplate-mobile-react) · [wayfinder](../../wayfinders/mobile-react.md) · [runbook](../../../guides/presentation/REACT-NATIVE.md)) |
| Shared product API backend | [`project-liberu-official-laravel-api`](https://github.com/liberusoftware/project-liberu-official-laravel-api) (or `/api/v1` parity on `project-liberu-official-laravel-go` / `project-liberu-official-laravel-rust`) | Authoritative HTTP composition root (Laravel PHP, Go, or Rust) ([backend guide](../../../guides/LARAVEL-API-BACKENDS.md) · [API plan](../api/revenue-and-care-orchestration.md)) |
| Capability React Native module skeleton | [`module-planned-liberu-revenue-and-care-orchestration-40451d50-react-native`](https://github.com/liberusoftware/module-planned-liberu-revenue-and-care-orchestration-40451d50-react-native) (`@liberusoftware/module-planned-liberu-revenue-and-care-orchestration-40451d50-react-native`) | Metro-compatible TypeScript mobile screens, hooks, and DTO validators ([foundation](https://github.com/liberusoftware/module-boilerplate-react-native) · [catalog](../../../modules/skeletons/mobile-react.md)) |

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
