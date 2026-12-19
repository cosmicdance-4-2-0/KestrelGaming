---
schema: 1
id: 2026-12-18-ap117-transport-center-and-scopes
kind: decision
scope: project:cosmicdance-4-2-0/ap_117_kestrel
status: active
evidence: user-stated
author: axiom
created: 2026-12-18
updated: 2026-12-18
sources: "Owner’s AP117 wish list and explicit Center choice on 2026-12-18. Inspected AP117 main b4a3ae3017651f49dc189f501830e8f1a6b1037b and Auralprint1 main 75e26348848f874329ca1ac95bb13576371ed2da."
---

# AP117 transport, three simultaneous views and a PSD scope

## Summary

The owner wants to revisit transport, allow hiding synthetic controls during file use, reuse 116 file management and playback ordering where practical, and display Left, Center and Right together. Add a visual PSD scope alongside the diagnostic. Eventually make the input PCM audible.

**Center decision for stereo.** Offer both a fixed sample average `(L + R) / 2` and the adaptive 116 behavior as explicitly labeled modes. No default was chosen. Mono layout, adaptive timing and mode-change behavior remain open. This is planning input during the 1B review. The [earlier UX proposal](handoffs/2026-11-18-ap117-ux0-parked-handoff-9a2d.md) remains parked.

## Evidence

- In 116, [Queue](https://github.com/cosmicdance-4-2-0/Auralprint1/blob/75e26348848f874329ca1ac95bb13576371ed2da/src/js/audio/queue.js) owns entry identity, navigation and shuffle. [End-of-track policy](https://github.com/cosmicdance-4-2-0/Auralprint1/blob/75e26348848f874329ca1ac95bb13576371ed2da/src/js/ui/ui.js#L1640-L1692) handles repeat and progression separately. Reuse that behavior without coupling the new source clock to the old media element.
- The [116 mixer](https://github.com/cosmicdance-4-2-0/Auralprint1/blob/75e26348848f874329ca1ac95bb13576371ed2da/src/js/audio/audio-engine.js#L535-L568) gives the active side full gain when just one side is below the silence threshold. Otherwise it averages. On Node 24.24.0 I fed precomputed signals separately to 117's RMS, FFT and PSD. With a 1,500 Hz left sine at 0.5 peak and silent right, full-left versus half-left gave ratios 2, 2 and 4 at 48 kHz with a 1,024-frame window. This checks the gain consequence only. It does not establish browser timing or a multi-channel implementation.
- The [117 channel selector](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/blob/b4a3ae3017651f49dc189f501830e8f1a6b1037b/src/main.js#L612-L618) restarts a selected channel at frame zero. A common file position matters when designing the next PCM interface. Keep the [provider rule](2026-12-18-ap117-provider-answer-b4a3.md) and label the mix that produced each Center measurement.

## Revisit when

At 1C design, check whether one accepted source span can support simultaneous L/C/R and eventual playback. Keep the original stereo output independent of Center analysis. Review scope, scheduling, defaults and compatibility before implementation. Neither application nor the release roadmap changed in this planning pass.
