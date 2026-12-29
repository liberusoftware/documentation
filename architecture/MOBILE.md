# Mobile application architecture

## Purpose and boundary

React Native/Expo and Flutter are optional clients for Liberu APIs. The Laravel application and core Composer modules remain authoritative for domain rules, persistence, authorization, tenancy, consent, audit, and integration workflows.

```text
Mobile client (React Native/Expo or Flutter)
        |
        | versioned HTTPS API, auth, idempotency, telemetry
        v
API presentation package
        |
        v
Core module actions, queries, policies, events, jobs
        |
        v
Persistence and provider adapters
```

Mobile clients must not query private module tables, infer permissions from hidden controls, or implement a second tenant resolver. Platform-specific code belongs in the mobile adapter and must be replaceable without changing the core domain package.

## Client responsibilities

Mobile packages own navigation, screen composition, local view state, platform permissions, secure storage integration, push/deep-link handling, cache policy, offline queue UX, accessibility behavior, and release configuration. They consume OpenAPI schemas and public resource/action contracts and map server errors into platform-appropriate feedback.

## Offline and synchronization

Offline support is capability-specific. Before enabling it, document data classification, cache ownership, expiry, encryption/wipe policy, mutation idempotency keys, retry/backoff, conflict resolution, server reconciliation, and user-visible pending state. A client cache is never an authorization source and must be invalidated after logout, account disablement, permission loss, or tenant change.

## Security and privacy

Use short-lived credentials, platform secure storage, least-privilege scopes, certificate/transport protections appropriate to the threat model, redacted crash/analytics payloads, and explicit revocation. Treat push notifications, deep links, files, clipboard contents, sensors, device identifiers, and all API responses as untrusted. High-risk actions require server-side recent authentication and policy checks.

## Release architecture

Maintain a support matrix for iOS, Android, device classes, OS versions, API versions, and native dependencies. Use signed reproducible builds, environment-specific configuration, staged rollout, crash/error monitoring with consent, feature kill switches, store compliance evidence, and rollback procedures. Enterprise profiles may add SSO, MDM, managed distribution, stronger device policy, and audit; personal/SME profiles should remain operable without that infrastructure.

## Verification

Test core contracts independently, then test API authorization and schemas, client state transitions, navigation/deep links, permission denial, offline/retry/conflict behavior, accessibility, localization, app lifecycle, upgrade/migration, and release artifacts on supported platforms.

Related documents: [API architecture](API.md), [security](SECURITY.md), [tenancy](TENANCY.md), [modules](MODULES.md), [mobile standard](../standards/MOBILE.md), [React Native standard](../standards/REACT-NATIVE.md), [Flutter standard](../standards/FLUTTER.md), and [mobile module index](../modules/mobile/README.md).

## Implementation runbooks

Build the device shells with the [React Native/Expo guide](../guides/presentation/REACT-NATIVE.md) or [Flutter guide](../guides/presentation/FLUTTER.md). Both cover API/session integration, native screen composition, offline recovery, reusable package publication and signed iOS/Android delivery. Start with the [shared foundation steps](../guides/presentation/README.md).


## Dart Mobile host

The `-dart-mobile` family is a separate native application boundary from the general `-mobile-flutter` family. It targets iOS and Android and consumes the matching `project-{product}-laravel-api` contract. Keep its application identity, release pipeline, secure storage, deep-link registration, permission declarations and module package identity independent.

Use platform-secure credential storage (Keychain on iOS and Keystore-backed storage on Android), tenant-scoped caches, explicit offline queue states and idempotency keys for commands whose response may be lost. Reconcile pending writes against the server before retrying. On logout or workspace switch, cancel queued work and purge scoped credentials, caches and drafts.

Mobile acceptance covers app/universal links, permission denial, safe areas, accessibility semantics, process death, foreground/resume, token expiry, offline recovery and signed builds on physical iOS and Android devices. A Flutter widget test alone does not verify native plugin behavior or store delivery.

## Dart Desktop host

The separate `-dart-desktop` family targets Linux, macOS and Windows. It is not a mobile layout stretched to a large viewport: desktop requirements include resizable windows, keyboard-first navigation, focus traversal, dense data tables, multi-window coordination, native file dialogs, printing and export workflows.

Persist only non-sensitive preferences such as window geometry. File and print operations must use user-selected destinations and server-authorized data projections. Use revision/ETag checks for concurrent edits across windows and devices; surface conflicts instead of silently overwriting newer records. Protect local caches with OS-backed facilities where available and scope them to the authenticated actor and tenant.

Desktop acceptance covers window resizing and restoration, keyboard-only operation, focus order, screen-reader semantics, safe file paths, print/export permissions, multi-window concurrency, installer integrity, signing/notarization and clean upgrade/uninstall behavior on each supported OS.

See the [Dart standard](../standards/DART.md) and [Dart implementation runbook](../guides/presentation/DART.md) for the host and package layout.
