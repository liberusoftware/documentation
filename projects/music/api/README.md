# Liberu Music: API

<!-- catalogue-status:start -->
This index preserves **22 module documents/spellings**. Counts are specifications, not released packages or deployed features. Exact source identities and aliases are in the [source map](../SOURCE-MAPPING.md); [shared ownership](../../../architecture/SHARED-MODULES.md) and [Next.js adapter homes](../../../modules/nextjs/OWNERSHIP.md) prevent alternate spellings from becoming competing implementations.
<!-- catalogue-status:end -->

Served by `project-music-daw-laravel-api` (Laravel PHP), or with `/api/v1` parity by **Laravel Go** (`project-music-daw-laravel-go`, [standard](../../../standards/LARAVEL-GO.md)) and **Laravel Rust** (`project-music-daw-laravel-rust`, [standard](../../../standards/LARAVEL-RUST.md)).

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

Proposed remote control and synchronization contracts. No endpoints are claimed to exist. HTTP and WebSocket traffic must never be a dependency of the audio callback.

See [product scope](../MUSIC.md), [architecture](../ARCHITECTURE.md), [surface support](../PRESENTATION.md) and [foundation adoption](../FOUNDATION.md). All 22 capabilities have a plan here; a plan does not imply equal feature support on every surface.

| Module document | Source/target reference | Related plans |
| --- | --- | --- |
| [Arrangement and Audio Editing — API](arrangement.md) | [Target/source map](../SOURCE-MAPPING.md#arrangement) | [core](../core/arrangement.md) · [nextjs](../nextjs/arrangement.md) |
| [Audio Devices and Monitoring — API](audio-devices.md) | [Target/source map](../SOURCE-MAPPING.md#audio-devices) | [core](../core/audio-devices.md) · [nextjs](../nextjs/audio-devices.md) |
| [Audio Engine and Transport — API](audio-engine.md) | [Target/source map](../SOURCE-MAPPING.md#audio-engine) | [core](../core/audio-engine.md) · [nextjs](../nextjs/audio-engine.md) |
| [Automation and Modulation — API](automation-modulation.md) | [Target/source map](../SOURCE-MAPPING.md#automation-modulation) | [core](../core/automation-modulation.md) · [nextjs](../nextjs/automation-modulation.md) |
| [Clip Launcher and Scenes — API](clip-launcher.md) | [Target/source map](../SOURCE-MAPPING.md#clip-launcher) | [core](../core/clip-launcher.md) · [nextjs](../nextjs/clip-launcher.md) |
| [Collaboration and Review — API](collaboration.md) | [Target/source map](../SOURCE-MAPPING.md#collaboration) | [core](../core/collaboration.md) · [nextjs](../nextjs/collaboration.md) |
| [Composition, Chords and Score — API](composition-score.md) | [Target/source map](../SOURCE-MAPPING.md#composition-score) | [core](../core/composition-score.md) · [nextjs](../nextjs/composition-score.md) |
| [Controllers and Hardware Integration — API](controllers.md) | [Target/source map](../SOURCE-MAPPING.md#controllers) | [core](../core/controllers.md) · [nextjs](../nextjs/controllers.md) |
| [Audio Effects and Amp Processing — API](effects.md) | [Target/source map](../SOURCE-MAPPING.md#effects) | [core](../core/effects.md) · [nextjs](../nextjs/effects.md) |
| [Export, Mastering and Delivery — API](export-mastering.md) | [Target/source map](../SOURCE-MAPPING.md#export-mastering) | [core](../core/export-mastering.md) · [nextjs](../nextjs/export-mastering.md) |
| [Instruments and Samplers — API](instruments.md) | [Target/source map](../SOURCE-MAPPING.md#instruments) | [core](../core/instruments.md) · [nextjs](../nextjs/instruments.md) |
| [Live Performance and Setlists — API](live-performance.md) | [Target/source map](../SOURCE-MAPPING.md#live-performance) | [core](../core/live-performance.md) · [nextjs](../nextjs/live-performance.md) |
| [Media Library and Content — API](media-library.md) | [Target/source map](../SOURCE-MAPPING.md#media-library) | [core](../core/media-library.md) · [nextjs](../nextjs/media-library.md) |
| [MIDI and Expressive Editing — API](midi-sequencing.md) | [Target/source map](../SOURCE-MAPPING.md#midi-sequencing) | [core](../core/midi-sequencing.md) · [nextjs](../nextjs/midi-sequencing.md) |
| [Mixer and Routing — API](mixer-routing.md) | [Target/source map](../SOURCE-MAPPING.md#mixer-routing) | [core](../core/mixer-routing.md) · [nextjs](../nextjs/mixer-routing.md) |
| [Plugin Hosting and Isolation — API](plugin-hosting.md) | [Target/source map](../SOURCE-MAPPING.md#plugin-hosting) | [core](../core/plugin-hosting.md) · [nextjs](../nextjs/plugin-hosting.md) |
| [Presets, Racks and Templates — API](presets.md) | [Target/source map](../SOURCE-MAPPING.md#presets) | [core](../core/presets.md) · [nextjs](../nextjs/presets.md) |
| [Projects and Sessions — API](projects.md) | [Target/source map](../SOURCE-MAPPING.md#projects) | [core](../core/projects.md) · [nextjs](../nextjs/projects.md) |
| [Recording and Take Comping — API](recording.md) | [Target/source map](../SOURCE-MAPPING.md#recording) | [core](../core/recording.md) · [nextjs](../nextjs/recording.md) |
| [Offline Storage and Synchronization — API](sync-offline.md) | [Target/source map](../SOURCE-MAPPING.md#sync-offline) | [core](../core/sync-offline.md) · [nextjs](../nextjs/sync-offline.md) |
| [Tempo, Meter and Groove — API](tempo-groove.md) | [Target/source map](../SOURCE-MAPPING.md#tempo-groove) | [core](../core/tempo-groove.md) · [nextjs](../nextjs/tempo-groove.md) |
| [Video and Timecode — API](video-timecode.md) | [Target/source map](../SOURCE-MAPPING.md#video-timecode) | [core](../core/video-timecode.md) · [nextjs](../nextjs/video-timecode.md) |
