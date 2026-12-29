# ACCOUNTING — Dart Mobile adapter

**Status:** Provisioned host repository exists; implementation status is recorded in [technology implementation inventory](../../../architecture/TECHNOLOGY-IMPLEMENTATION-STATUS.md). A repository or host scaffold is not proof of a completed product feature adapter.

## Host boundary

The Dart Mobile host targets iOS and Android. It consumes the product's versioned Laravel API and does not own server-side domain rules, authorization, tenant resolution, financial/clinical invariants or audit persistence. Keep its native application lifecycle, storage, permissions, platform integrations and release process separate from the general Flutter host.

## Product repository

- [project-accounting-erp-dart-mobile](https://github.com/liberusoftware/project-accounting-erp-dart-mobile)
- [Dart standard](../../../standards/DART.md)
- [Dart presentation runbook](../../../guides/presentation/DART.md)
- [Mobile and desktop architecture](../../../architecture/MOBILE.md)
- [API architecture](../../../architecture/API.md)
- [Dart Mobile wayfinder](../../wayfinders/dart-mobile.md)

## Required implementation evidence

Record the pinned source commit, application entry points, real capability screens, typed API DTOs, repository/service implementations, authentication and tenant-scoped cache behavior, error/retry/idempotency semantics, accessibility, platform tests, signed build artifacts and release/rollback procedures. Desktop acceptance includes keyboard/focus navigation, resizing, file/print/export and multi-window behavior. Mobile acceptance includes safe areas, process death, background/resume and platform permissions.

Until that evidence is linked, describe the repository as a host scaffold or provisioned shell—not as a completed feature implementation.
