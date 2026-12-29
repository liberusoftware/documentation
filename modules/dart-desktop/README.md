# Dart Desktop module adapters

**Status:** Shared package-family index. Product host indexes document planned adapter boundaries; they do not assert that every module package exists or is published.

## Package contract

Each reusable package has one capability owner and a stable Dart public export. Keep application navigation, authentication/session lifecycle, platform identity, tenant resolution and deployment in the host. Declare supported platforms in pub metadata, use sound null safety, typed DTOs and explicit repository contracts, and avoid importing plugins that are unavailable on the target platform.

## Host and implementation references

- [Dart engineering standard](../../standards/DART.md)
- [Dart presentation runbook](../../guides/presentation/DART.md)
- [Mobile and desktop architecture](../../architecture/MOBILE.md)
- [Capability skeleton catalog](../skeletons/dart-desktop.md)
- [Dart desktop wayfinder](../../projects/wayfinders/dart-desktop.md)

## Publication and verification

A package is publishable only after its source repository, package name, version, supported-platform metadata, tests and release tag have been verified. During development use a local path dependency; replace it with a reviewed immutable tag or hosted package version before release. Host and package tests must run independently. Do not infer implementation or publication from a catalog row.
