# Dart standard

## Scope and ownership

Dart is used by the independent `-dart-mobile` and `-dart-desktop` host families as well as Flutter-based packages. These are distinct from the general `-mobile-flutter` host. A Dart client is a presentation and offline-workflow boundary; it must not duplicate Laravel domain invariants, authorization, tenancy, financial calculations or audit ownership.

- **Dart Desktop:** Linux, macOS and Windows; window lifecycle, keyboard/focus navigation, file dialogs, printing, local cache and desktop packaging.
- **Dart Mobile:** iOS and Android; application lifecycle, deep links, permissions, secure storage, background/resume and mobile distribution.
- **Flutter Mobile:** the separately documented Flutter host and package family. Do not silently substitute its repository identity for Dart Mobile.

## Language and package requirements

- Require sound null safety, current stable Dart constraints, strict analysis and a committed `pubspec.lock` for applications.
- Prefer immutable domain-facing DTOs, sealed result/state types and explicit conversion at the transport boundary.
- Keep public exports small and stable; use `lib/src/` for implementation and declare supported platforms in package metadata.
- Avoid dynamic JSON propagation. Validate required fields, numeric ranges, enum values and timestamps when constructing DTOs.
- Use dependency injection for API clients, clocks, storage and platform services so domain-facing code remains testable.
- Pin or constrain dependencies deliberately; review native plugin support and transitive permissions before adoption.

## API, identity and tenant isolation

Clients consume the matching `project-{product}-laravel-api` OpenAPI 3.1 contract. Generate or maintain typed DTOs from the published schema and test compatibility against the contract in CI. Treat `401`, `403`, `409`, `412`, `422`, `429` and retryable transport failures as distinct states. Mutating requests use server-issued idempotency keys; retries must reuse the original key until the operation is resolved.

Store refresh credentials only in platform-backed secure storage. Scope cached records and queued drafts by authenticated actor and active tenant/workspace. On logout or tenant switch, cancel pending work and purge all scoped secrets and data. Never treat a client-supplied tenant identifier as authorization.

## Desktop host requirements

- Use resizable layouts, accessible semantics, keyboard traversal and discoverable shortcuts.
- Persist window geometry and non-sensitive preferences only; do not persist authorization decisions.
- File open/save and print/export flows must use explicit user selection, safe path handling and server-authorized projections.
- Protect multi-window editing with revision checks and `If-Match`; show conflicts rather than overwriting newer server state.
- Verify signing, notarization/packaging, auto-update integrity and installation/uninstallation on each supported OS.

## Mobile host requirements

- Respect safe areas, system back behavior, platform navigation conventions, screen readers, text scaling and reduced motion.
- Validate universal/app links and never place credentials or sensitive data in URLs or analytics.
- Request permissions just in time and explain the feature requiring them; degrade gracefully when denied.
- Reconcile uncertain writes with the original idempotency key after connectivity returns; do not blindly replay commands.
- Test foreground/background transitions, process death, token expiry, offline cache expiry and secure-data cleanup on physical devices.

## Quality gates

Run `dart format --set-exit-if-changed .`, `dart analyze`, and `dart test` for pure Dart packages. Flutter hosts additionally run `flutter analyze`, `flutter test`, and signed native build checks for every declared target. Unit tests do not replace device/OS integration tests, accessibility review, security review or release-signing verification.

Related: [Dart technology reference](../technologies/DART.md), [Flutter standard](FLUTTER.md), [mobile architecture](../architecture/MOBILE.md), [Dart presentation runbook](../guides/presentation/DART.md), and [module architecture](../architecture/MODULES.md).
