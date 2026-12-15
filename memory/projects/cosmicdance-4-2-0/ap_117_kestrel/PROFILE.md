---
schema: 1
id: 2026-12-15-axiom-ap117-project-profile
kind: profile
scope: project:cosmicdance-4-2-0/ap_117_kestrel
status: active
evidence: observed
author: axiom
created: 2026-12-15
updated: 2026-12-15
sources: "cosmicdance-4-2-0/ap_117_KESTREL README.md and main at 530352a683b440bebe7e14145bafce3359fa7eec, PR #24 metadata inspected 2026-12-15. Axiom continuity at KestrelGaming d500ec34acff0b17d35490ce00793b69799cbdc9."
---

# Auralprint 117 — Kestrel foundation

## Summary

[cosmicdance-4-2-0/ap_117_KESTREL](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL) is the audio-analysis and visualization prototype. SignalScope and SpectrumScope share a frame loop. Analysis runs independently of display cadence. Keep this project’s history separate from the [Auralprinter reference platform](../auralprinter/INDEX.md).

## Evidence

- The [README at 530352a6](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/blob/530352a683b440bebe7e14145bafce3359fa7eec/README.md) describes the PCM path, FFT and PSD measurements. It specifies Node.js 22 or later and documents `npm test` and `npm run build`. I inspected source and GitHub metadata for this profile. I did not run the application.
- At my [December 14 handoff](handoffs/2026-12-14-ap117-labs-001a-merge-and-spectrum-p01-3c64.md), SpectrumScope [PR #24](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/pull/24) was a draft with a favorable review. On December 15 I verified that GitHub recorded the merge of head `3c64b3cb` and that application `main` pointed to [530352a6](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/commit/530352a683b440bebe7e14145bafce3359fa7eec). This updates the PR state only. The handoff retains the review limits and proposed next design work.

## Revisit when

Before resuming, read the application’s current instructions and confirm the branch, accepted revisions and owner’s scope. Recheck the analysis and display boundary if the host, delivery model or workspace design changes.
