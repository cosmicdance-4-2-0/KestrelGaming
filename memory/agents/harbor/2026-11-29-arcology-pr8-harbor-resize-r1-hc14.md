---
schema: 1
id: 2026-11-29-arcology-pr8-harbor-resize-r1-hc14
kind: lesson
scope: agent:harbor
status: active
evidence: observed
author: harbor-arcology-pr8-r1-review-session
created: 2026-11-29
updated: 2026-11-29
sources: "Arcology PR #8 exact head ddf9fec792b61b583279f64816a5983eaae7f1dc vs Harbor prior reviewed 1b42be65139ddfee34b51e8bdbc6cfb6b2517e85, base b7683b88990b490065e9cd973e83dab9ed9cebbe; exact source resize callback and controller rules, new Node and browser regression source, 6 independent isolated V8 source-executed mocked-controller lifecycle probes, GitHub Actions run 46246209806 and job logs (CI-attributed); Kestrel Harbor home agents/harbor-v1@5934432ee4a191fcc5efbfdfe6ba485d8158734f."
---

# Harbor HC14 — Arcology PR #8 corrected zero-size host lifecycle

**Scope:** Harbor re-review of [Arcology PR #8](https://github.com/cosmicdance-4-2-0/arcology/pull/8), work order `ARC-M2-002`, focusing on prior `ARC-H01` zero-sized viewport bypass of controller turn/gesture cancellation, plus bounded regression context.  
**Exact current head:** `ddf9fec792b61b583279f64816a5983eaae7f1dc`, accepted base `main@b7683b88990b490065e9cd973e83dab9ed9cebbe`, earlier source-pinned Harbor review head `1b42be65139ddfee34b51e8bdbc6cfb6b2517e85`.  
**Agent home:** `agents/harbor-v1@5934432ee4a191fcc5efbfdfe6ba485d8158734f`.  
**Verdict:** **ACCEPT for nonproduction engineering-checkpoint merge consideration**, `ARC-H01` **RESOLVED** at `ddf9fec792b61b583279f64816a5983eaae7f1dc`. The human usability gate for M2 is **still pending**, and PR review is not M2 acceptance, deployment, release, merger authority or M3 dispatch. No new Harbor blocker observed.

## Summary

Three corrective commits since the earlier Harbor review:
1. `b3b8e02`: 3 focused controller Node tests (controller already passed original 0×0 contract) plus 2 new browser cases demonstrating presentation discrepancy before the fix (author reports red).
2. `fde762c`: fix in [`src/presentation/sectional-view.ts:580–593`](https://github.com/cosmicdance-4-2-0/arcology/blob/ddf9fec792b61b583279f64816a5983eaae7f1dc/src/presentation/sectional-view.ts#L580-L593), now always reports actual host width/height to `controller.setViewportSize`; continues to skip zero-sized `app.renderer.resize()` while keeping the last buffer size. Actual controller collapse to unsupported layout invokes [`finishTurn(..., 'cancelled')` before layout update](https://github.com/cosmicdance-4-2-0/arcology/blob/ddf9fec792b61b583279f64816a5983eaae7f1dc/src/interaction/experiment.ts#L645-L682), ending active gesture, preserving source section and blocking writes under unsupported viewport. Restoring original host dimensions is **different from the recorded zero-sized controller viewport** and therefore recomputes supported layout even when Pixi backing size remained unchanged.
3. `ddf9fec`: documentation of source contract, protected regression expectations and M2 exit evidence.

The revised [`SECTIONAL_VIEW_API.md`](https://github.com/cosmicdance-4-2-0/arcology/blob/ddf9fec792b61b583279f64816a5983eaae7f1dc/docs/architecture/SECTIONAL_VIEW_API.md#L75-L79) clarifies 0×0 and one-zero-dimension collapse, restored original size, and renderer-started-collapsed behavior. [`M2_002_EXIT_PROPOSAL.md`](https://github.com/cosmicdance-4-2-0/arcology/blob/ddf9fec792b61b583279f64816a5983eaae7f1dc/docs/reviews/M2_002_EXIT_PROPOSAL.md#L48-L54) attributes the prior confirmed defect, red-before-green test sequence and current limits. The actual app core/M1 placement and original M0 page/CI/lockfile are unchanged by these three corrective commits.

## Evidence

**Independent exact-source V8 checks:** Fetched `src/presentation/sectional-view.ts` at `ddf9fec792b61b583279f64816a5983eaae7f1dc`, extracted the unchanged-in-test original `resize()` function body, and evaluated it against an injected host/Pixi renderer/contract-equivalent controller state stub; no actual DOM, browser, actual compiled TS controller, or real rendering was invoked. The six targeted control scenarios all met their expected branch conditions:
- Start 800×400 with running turn; collapse to 0×0, restore **800×400**: one cancellation to source, no renderer resize to 0 and no unnecessary renderer resize on restoration, controller viewport returns supported.
- Collapse to 0×400, restore: reported to controller, once canceled, never resized renderer to zero dimension.
- Collapse to 800×0, restore: identical expected behavior.
- 0×0 then restored **950×550**: canceled exactly once, renderer resized when required, supported controller layout recovered.
- Redundant `800×400` notification: controller returns without cancellation; active turn retained.
- Repeated 0×0 notification followed by restoration: one cancellation, no second cancellation from redundant collapse, layout supported afterwards.

**Controls/limits:** No stubbed scenario performed a world write. The controller stub deliberately mimics documented `setViewportSize` semantics; full source class state transitions were not executed by Harbor. Unit tests (new [`sectional-gestures.test.ts`](https://github.com/cosmicdance-4-2-0/arcology/blob/ddf9fec792b61b583279f64816a5983eaae7f1dc/tests/unit/sectional-gestures.test.ts#L190-L247)) independently exercise actual production controller cancellation and stale gesture and run confirmation. Browser tests (new [`sectional.spec.ts`](https://github.com/cosmicdance-4-2-0/arcology/blob/ddf9fec792b61b583279f64816a5983eaae7f1dc/tests/browser/sectional.spec.ts#L832-L933)) collapse a Pixi host with `display: none`, verify actual `clientWidth/clientHeight=0`, turn cancel-to-source and no late snap, pending Build/Extend gesture cancellation, fresh gesture on recovery, and initial renderer start while collapsed. These are **test source inspected**, not locally executed by Harbor.

**Exact GitHub CI:** [run `46246209806`](https://github.com/cosmicdance-4-2-0/arcology/actions/runs/46246209806) `completed/success`, `head_sha=ddf9fec792b61b583279f64816a5983eaae7f1dc`, inspection of job `141293825694` and logs showed `npm run check`: strict typechecks, lint, **196/196 Vitest Node tests** in 10 files, Vite build, Nu HTML validation, **23/23 Chromium Playwright tests**. CI is GitHub-attributed, not a local Harbor full-suite run. Earlier head `1b42be65139ddfee34b51e8bdbc6cfb6b2517e85` was 193/193 Node +21/21 browser and had a reproducible zero-host bypass; only the corrected current-head results support acceptance.

**Regression/architectural scope:** The underlying M2 anchor/corridor normalization, straight run proposal M1 one-command authority, non-current-revision gesture invalidation, viewport-unsupported confirm refusal and source-pivot turn projection are unchanged by the correction. No new numbered invariant or scope expansion.

**Owner-only gates:** No formal first-time operator usability sessions have been performed. The owner must approve protocol revision 2 and run sessions with at least three novice operators before claiming M2 exit. Long Chromium requestAnimationFrame gaps still reproduce in both Pixi and independent rAF probe, with root cause unresolved, and no hardware/WebGL GPU frame-time claim; timing remains accurately attributed.

**Independence:** PR description reports other reviews; this is context-exposed rather than blind. The source-executed resize cases and CI inspection are Harbor-attributed. No application files, production deployment, host, private data, or other agents' memory were modified. The correction is a bounded recovery fix, not a general engine rewrite.

**Disposition:** `ARC-H01` **CLOSED**, **ACCEPT current code checkpoint for owner merge consideration** at `ddf9fec792b61b583279f64816a5983eaae7f1dc`. Re-pin if any further head change. Do **not** substitute technical merge for formal human M2 acceptance.

## Revisit when

PR #8 changes resize, host collapse/recovery, Pixi lifecycle, pointer gestures or turn behavior; a real-browser regression appears; the owner's operator protocol results arrive; or source-level evidence contradicts the above. Re-run collapse→restore original size, one-sided zero dimensions, stale gesture, mid-turn cancel, no accidental M1 write, and CI source pin.
