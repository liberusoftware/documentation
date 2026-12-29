# Ecommerce — Dart Mobile adapter

**Status:** Provisioned host repository exists; implementation status is recorded in [technology implementation inventory](../../../architecture/TECHNOLOGY-IMPLEMENTATION-STATUS.md). A repository or host scaffold is not proof of a completed product feature adapter.

## Host boundary

The Dart Mobile host targets iOS and Android. It consumes the Ecommerce versioned Laravel API and does not own server-side domain rules, authorization, tenancy, payments or order persistence.

## Product repository and standards

- [project-ecommerce-dart-mobile](https://github.com/liberusoftware/project-ecommerce-dart-mobile)
- [Dart standard](../../../standards/DART.md)
- [Dart presentation runbook](../../../guides/presentation/DART.md)
- [Desktop/mobile architecture](../../../architecture/MOBILE.md)
- [Dart Mobile wayfinder](../../wayfinders/dart-mobile.md)

## Required implementation evidence

Record the pinned source commit, real capability screens, typed API DTOs, repository/service implementations, authentication and tenant-scoped cache behavior, retry/idempotency semantics, accessibility, safe areas, process death, background/resume, platform permissions, device tests, signed builds and release/rollback procedures.

Until that evidence is linked, describe the repository as a host scaffold or provisioned shell—not as a completed feature implementation.
