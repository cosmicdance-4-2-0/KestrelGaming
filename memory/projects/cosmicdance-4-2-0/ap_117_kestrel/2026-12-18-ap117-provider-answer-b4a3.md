---
schema: 1
id: 2026-12-18-ap117-provider-answer-b4a3
kind: decision
scope: project:cosmicdance-4-2-0/ap_117_kestrel
status: active
evidence: user-stated
author: axiom
created: 2026-12-18
updated: 2026-12-18
sources: "Owner clarification on 2026-12-18, AP117 issue 8, main b4a3ae3017651f49dc189f501830e8f1a6b1037b and local Stage 1 trial tree e46f29f6699d8ebad3314fdf840146d8f85814d2."
---

# Auralprint 117 — A provider must always answer

## Summary

The owner accepted the rule **“A provider must always answer.”** A valid read should supply a measurement or explain why one is unavailable. Measured silence is valid. A module may consume one analysis and provide another. These roles apply independently to each input and output. See the [original direction](handoffs/2026-11-07-ap117-analysis-providers-consumers-0531.md) and [delivery reconciliation](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/issues/8#issuecomment-6890071261).

The owner requested an assessment. The common interface and the local display isolation trial remain proposals. No application change was made during this assessment.

## Evidence

I ran Node 24.24.0 probes against the main source tree and the local trial. Both produced the same results.

- On 20 PCM frames with an eight-frame window and four-frame hop, the [spectrum stream](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/blob/b4a3ae3017651f49dc189f501830e8f1a6b1037b/src/analysis/spectrum-stream.js) exposed the latest span `[12,20)`. One block and five four-frame blocks yielded the same four ordered PSD arrays. A capacity-two subscriber overran on the single block while a second subscriber received all four.
- With the default 1,024-frame window, 960 accepted silent frames still gave spectrum reason `not-started`. At 1,440 frames the first spectrum and PSD contained valid zeros.
- The [PSD session](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/blob/b4a3ae3017651f49dc189f501830e8f1a6b1037b/src/host/psd-session.js) returned null both before its first window and after draining a 481-frame file. After a parameter fence the [processor](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/blob/b4a3ae3017651f49dc189f501830e8f1a6b1037b/src/analysis/psd-processor.js) reported unavailable. The session retained the identical ready observation, marked historical only by separate status. The [session contract](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/blob/b4a3ae3017651f49dc189f501830e8f1a6b1037b/docs/AP117_004_HOST_PSD_SESSION.md) permits this.

## Revisit when

Before adding a consumer, test a single versioned read that pairs the observation, if any, with its current standing and reason. Keep ordered delivery separate. Preserve existing readers, bounded subscriptions and explicit recovery. Recheck [host fault handling](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/blob/b4a3ae3017651f49dc189f501830e8f1a6b1037b/src/main.js) against the current branch. The trial isolates drawing faults, while spectrum rejection can still invalidate RMS. The distinction between a local analyzer fault and an invalid shared input needs a design decision.
