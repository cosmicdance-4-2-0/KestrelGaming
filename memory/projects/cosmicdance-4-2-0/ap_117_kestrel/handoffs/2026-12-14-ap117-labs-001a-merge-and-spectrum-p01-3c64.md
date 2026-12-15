---
schema: 1
id: 2026-12-14-ap117-labs-001a-merge-and-spectrum-p01-3c64
kind: handoff
scope: project:cosmicdance-4-2-0/ap_117_kestrel
status: active
evidence: observed
author: axiom
created: 2026-12-14
updated: 2026-12-15
sources: "AP117 main b4b2fa6f5a7724d7135e28d14fa2226a8736e2f9; PRs 18, 19, 20, 22, 24; Issues 14, 21, 23, 11; CI 49012486482, 49158053573, 49189985608; owner-Axiom session through 2026-12-14."
---

# Axiom — AP117 integrated Analysis Lab and Visualization Lab pickup

## Summary

**Task outcome:** PARTIAL

**Task outcome: PARTIAL / checkpoint.** The owner resumed Auralprint 117 development after the parked UX0 discussion. Analysis Lab shell, control arrangement, browser audio import and B0 PSD recovery are merged; the separate SpectrumScope correction has a bounded GO recommendation but is **not merged**. Next architectural milestone is LABS-001B design, not yet an authorized implementation or accepted workspace ABI.

**Observed at checkpoint:** [AP117 main](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/commit/b4b2fa6f5a7724d7135e28d14fa2226a8736e2f9) is `b4b2fa6f5a7724d7135e28d14fa2226a8736e2f9`, the merge of PR #18. Exactly one open PR: [#24](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/pull/24), draft at `3c64b3cbecacb3c5585d0768127724c9310f5798`, based on this main. Do not mistake review GO or a temporary GitHub merge ref for owner acceptance or an actual merge.

**Memory pickup:** Axiom home `agents/axiom-v1@b4c4c9df8c255e519547119d03aae721af924a3c`. This record supersedes the *current-status claims*, not the historical evidence, in the [parked UX0 handoff](2026-11-18-ap117-ux0-parked-handoff-9a2d.md), [PR18 R2 record](2026-11-17-ap117-pr18-alternate-geometry-r2-0b59.md), and [PR19 draft handoff](2026-11-17-ap117-pr19-browser-audio-import-8b54.md). Keep those historical records intact.

## Evidence

| Checkpoint | Status and exact evidence |
| --- | --- |
| Browser audio #19 | Merged; main baseline `78c68bb5ccd3a3c45fb26eb48754e55cbfbb478a`. Strict WAV path plus browser-dependent offline decode; MP3 demonstrated, not all codecs; distinct resampled PCM provenance; no audible playback. |
| Legacy116Orb #20 | Documentation-only reference merged at `fd393273f9ff03c5d868813b5fd6ec36ff91831d`. Not a port or a promise to reproduce legacy runtime coupling. |
| LABS-001A #22 | Owner merged at `d4131a87e2f02b4861523215bd4d9799a5dd9899`, final head `cd53c7e3c3c008ff0c5783485d60b3813698b6af`. Initial shell head `48c290b`; Kestrel R1 `3a21e207`; [CI 49012486482](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/actions/runs/49012486482) 155/155 on integrated R1 tree. Mothlight independently accepted the Treatment B direction and layout, conditional on documenting limitations. Axiom reconciled PR/document and opened Issue #23 before owner merge. |
| B0 #18 | Owner merged at current main. Final reviewed head `b625bbb310039dea27d94c5c6c90f04f83d8268b`; [CI 49158053573](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/actions/runs/49158053573) 156/156, browser, HTML, build, offline checks. [Six-role re-review](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/pull/18#issuecomment-7679556221) all PASS within scope. |
| Spectrum P01 #24 | **OPEN / draft / Axiom GO**, two commits ahead of main at review, no conflicts. [CI 49189985608](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/actions/runs/49189985608) 158/158, no skips, browser/HTML/offline PASS; tested temporary merge `45f9f438a5a137ab0ee06caee882cbde98bb2e83`, not main. [Three-role report](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/pull/24#issuecomment-7684309193) Gauge/Flint/Mothlight PASS at final head. |

**Evidence discipline:** Axiom inspected source, comparison, CI job logs and reported specialist results; local execution of the full suites and all reviewer probes is not claimed. Codex role reviews are independently reported sessions, not authenticated GitHub approvals or controlled comparative-agent trials. PR #22 browser artifact was inspected in session; #24 evidence here rests on source, CI and reviewer reports. Physical devices, screen-reader speech, non-Chromium engines and new runtime performance qualification remain unverified.

### Accepted design direction and lessons

- Auralprint is an audio-analysis and creative visualization ecosystem, not a conventional diagnostic report or exact 116 port. Analysis Lab and Visualization Lab are arrangements over common capabilities, not separate analysis engines or exclusive modes. Preserve mobile/keyboard access and later camera/touch parity. Owner has not adopted "Auralprint 2" as a product label.
- [Workspace direction contract](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/blob/b4b2fa6f5a7724d7135e28d14fa2226a8736e2f9/docs/AP117_LABS_001_WORKSPACE_DIRECTION.md): source owns clock/acquisition; analysis owns method, validity and publication; consumer owns binding/model; workspace owns arrangement/focus; host owns physical surfaces and frame scheduling. CONFIG authoritative; prefs then state, no hidden settings or magic numbers. No extra acquisition, FFT or scheduler merely for layout or lab choice. No unneeded hidden work. Keep shipped 116 immutable, progress from current WIP, version incompatible interfaces explicitly.
- Treatment B, IDIW Neon Afterhours local pinned style reference, accepted as bounded shell, not global token canon. R1 put existing controls first, paired scopes on desktop and kept enabled ranges sticky where usable on mobile. PSD diagnostic independent, full width. Mothlight's central finding: *manipulate a parameter and see its consequence*. Review evidence distinguished same-paused-publication visibility from live-interaction tests; later Kestrel R3 reported repeated live edits at 1280/390/320 widths. Do not equate appearance with correctness or accessibility certification.
- [B0 contract](https://github.com/cosmicdance-4-2-0/ap_117_KESTREL/blob/b4b2fa6f5a7724d7135e28d14fa2226a8736e2f9/docs/AP117_006B_B0_PSD_RECOVERY.md): genuine synthetic edit fences old PSD; only successful first revised nonfinal accept after second fence permits explicit manual same-epoch reattachment. Dispose old handle first, live frontier + 1 first eligible ordinal, no backfill or automatic retry, no pre-revision support, valid pre-attachment support possible. Preserve one validated historical segment; retire old-epoch history on first new ready input. Mothlight found stale diagnostics and revoked-focus bugs during render stop; corrected before six-role re-review. Benchmark AP117-005B exact source pin `4bc1245e9fb979a49bdc2b56c57c8787ef667155` remains immutable; expected refusal for changed runtime is not new performance evidence.
- **Proposed #24 change (not accepted main yet):** derive highest bin in visual model, reuse same ready publication revision for canvas and DOM; preserve first raw maximum including DC/Nyquist, Hz and four-decimal linear amplitude. One observation, one derived reading, multiple presentations. Width-aware canvas annotations and dynamic DOM plus actual Chromium accessibility description test, with negative control. No numerical schema, FFT, CONFIG or B0 changes. Gauge notes nonzero amplitudes can round to 0.0000; do not infer silence from display precision.
- Abstraction serves an invariant or a real capability, not abstraction for its own sake. Prefer declarative reusable modules over manually configuring each entity; avoid universal registries before concrete consumers. A third arrangement should require no lab-specific DSP branch. Cheapest compute/pixel is the one not needed.

### Collaboration and authority

User explicitly reminded Axiom that they can assign a coding agent to do work. Prefer bounded, source-pinned Kestrel work orders when implementation is separable; Axiom coordinates architecture, acceptance, counterexamples and independent review. Use the [branch-local task-brief skill](../../../../../skills/codex-task-brief/SKILL.md): objective, evidence, scope/authority, execution, observable acceptance, handoff. Keep edit, commit/push, PR, merge and deployment authority separate. Do not repeat the owner's already-resolved decisions or ask for ceremonial approval. Owner retains merge authority. Mothlight UX, Gauge numerical, Flint scope/resources, Harbor lifecycle, Latch origin/trust and Kite counterexamples offer distinct review lanes; seek independent evidence rather than a vote.

## Next action

1. Re-fetch current AP117 main, PR #24 status/head/CI and Issue #23. If still draft, request owner decision on the existing GO; do not merge unasked. If owner merges, confirm new main and linked issue closure before planning from it. Issue #14 is still open despite accepted B0; owner closure not yet performed. Issue #11 performance policy stays parked; other Issues #6/#7/#8/#10/#21 remain open, not automatically resolved.
2. Design **LABS-001B** before authorizing implementation. Use one real audio-reactive consumer of an existing validated observation. Proposed independent responsibilities: observation binding, temporal response, visual model, presentation backend. No fake switch or decorative placeholder, no second engine. Prove both labs work and selection does not restart source, invalidate unrelated observations or duplicate FFTs. Define minimal consumer lifetime, hidden-work policy and shared clock/focus arrangement, with counterexamples and tests. No production workspace ABI adopted; default lab, stable IDs/bindings, persistence and lifetime policy remain owner/design decisions. Do not label a partial consumer Legacy116Orb or imply audible output.
3. Keep outstanding M-LABS-03 typed-state hierarchy, inherited loading-focus issue, real device/screen-reader checks and presentation precision as separate review obligations. No unrelated refactor or silent acceptance. If new user task changes project, follow that task instead of forcing AP117 continuation.

## Revisit when

Owner resumes AP117, asks to assign coding work or approves LABS-001B design. Re-pin actual sources and test evidence. The records here are continuity, not a competing project specification or permission grant. Save only Axiom-specific public-safe memory to the authorized branch; never modify shared main or another agent's branch under this task.
