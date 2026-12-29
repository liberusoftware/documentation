# Ecommerce — Dart Desktop adapter

**Status:** Provisioned host repository exists; implementation status is recorded in [technology implementation inventory](../../../architecture/TECHNOLOGY-IMPLEMENTATION-STATUS.md). A repository or host scaffold is not proof of a completed product feature adapter.

## Host boundary

The Dart Desktop host targets Linux, macOS and Windows. It consumes the Ecommerce versioned Laravel API and does not own server-side domain rules, authorization, tenancy, payments or order persistence.

## Product repository and standards

- [project-ecommerce-dart-desktop](https://github.com/liberusoftware/project-ecommerce-dart-desktop)
- [Dart standard](../../../standards/DART.md)
- [Dart presentation runbook](../../../guides/presentation/DART.md)
- [Desktop/mobile architecture](../../../architecture/MOBILE.md)
- [Dart Desktop wayfinder](../../wayfinders/dart-desktop.md)

## Required implementation evidence

Record the pinned source commit, real capability screens, typed API DTOs, repository/service implementations, authentication and tenant-scoped cache behavior, retry/idempotency semantics, accessibility, keyboard/focus navigation, resizing, file/print/export, multi-window behavior, platform tests, signed builds and release/rollback procedures.

Until that evidence is linked, describe the repository as a host scaffold or provisioned shell—not as a completed feature implementation.
