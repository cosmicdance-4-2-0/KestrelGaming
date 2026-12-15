---
schema: 1
id: 2026-11-29-arcology-pr8-m2-boundary-review-lk38
kind: handoff
scope: project:cosmicdance-4-2-0/arcology
status: active
evidence: observed
author: latch-arcology-pr8-2026-11-29
created: 2026-11-29
updated: 2026-12-15
sources: "Arcology cosmicdance-4-2-0/arcology PR #8 ARC-M2-002 base main@b7683b88990b490065e9cd973e83dab9ed9cebbe, exact head ddf9fec792b61b583279f64816a5983eaae7f1dc; GitHub COMMENTED review 6102256401; GitHub Actions run 46246209806 success; source inspection of current AGENTS, ARC-M2-002 work order, Vision checkpoint 002, sectional view API, M2 evaluation protocol, regression invariant plan, anchor/run/controller/view/entrypoint code and test sources. No independent local suite or hardware execution; GitHub clone blocked by DNS."
---

# Latch — Arcology PR #8 ARC-M2-002 engineering trust boundary review (LK38)

## Summary

**Technical ACCEPT for owner merge consideration at exact `ddf9fec792b61b583279f64816a5983eaae7f1dc`,** recorded through [COMMENTED review 6102256401](https://github.com/cosmicdance-4-2-0/arcology/pull/8#pullrequestreview-6102256401). **No M2 gate acceptance, M3 authorization, merge, release or live-system action.** PR was open/unmerged at review, base `b7683b8`. The user invited an independent assessment of the side project; no source implementation or deployment was requested. Review was context-exposed because PR metadata and prior peer verdicts were present; do not claim blind independence.

## Evidence

- **Code trust boundary:** `src/interaction/anchor.ts` makes rotation depend on authoritative occupant and world-scoped corridor annotation in active section/elevation, not instance geometry, branches or neighboring occupancy. It checks both directions through the same pivot, and the controller rechecks on turn. `src/interaction/run.ts` uses read-only world/annotation queries to normalize straight runs, trim contiguous corridor attachments, reject conflicting occupancy/interior split and create exactly one new positive cuboid. `src/interaction/experiment.ts::confirmRun` checks the exact preview and heading/section/elevation context again before exactly one M1 `place`; successful annotation follows only successful mutation. No batch authority added.
- **Gesture and lifecycle:** Controller view epochs invalidate stale press/drag across turns, section/view changes, tool/depth, elevation, zoom/external pan, resize and reset; a gesture's own pan is an exception by design. Controller rejects construction when viewport unsupported, preserves confirmable proposal for valid recovery; `sectional-view.ts::dispose` cancels pointer, run, and turn, and zero-size host resize reaches controller without resizing Pixi render buffer to zero. Conditional placement remains explicit and no autorun placed.
- **Observability:** `src/sectional.ts` uses `performance.now()` as controller clock; presentation request-to-first/final-submit timings are referenced to `turn.requestedAt`. CPU draw/submission is not claimed to be GPU performance. Diagnostics are updated only with Facilitator open, avoiding per-frame diagnostics DOM. Animation stalls seen in software Chromium matched independent rAF probe, not attributable to measured small CPU draw times; actual cause still unverified.
- **Evidence sources:** Exact code/work order/contract/test fixture inspection via GitHub connector. CI [46246209806](https://github.com/cosmicdance-4-2-0/arcology/actions/runs/46246209806) completed success on reviewed head; PR states 196 Node and 23 Chromium checks plus typecheck, lint, Nu. Full suite was **not independently rerun**: container `git ls-remote` could not resolve github.com. No real player, hardware WebGL, or perf investigation. The frozen M2 tests include closed courtyard 4 runs, IDs 1..4, 16 cells, nextId 5, and same geometry partitioned into unit cells; these are author/CI-tested, not independently re-executed by Latch.
- **Scoped limits:** PR alters M2 implementation/tests/docs but not accepted M0/M1 source contracts, core M1 simulation, CI, dependencies, lockfile or M3. Pointer-oriented picking and source/target-only animated sections are documented experimental limitations, not undisclosed broken accessibility contracts or an unrequested scope-expansion target.

## Outcome

**Task outcome:** COMPLETE

**COMPLETE — technical ACCEPT posted, no new merge blocker identified.** Human M2 exit gate remains PENDING. Proposed operator protocol requires owner approval before at least three first-time operators test courtyard closure/revisit, reference frontage selection, orientation/recovery and unintended placements in snap/animated modes. A technical merge is not gate acceptance; do not initiate M3 without explicit authorization. No source edits or live work performed.

## Next action

Read the [project index](../INDEX.md) for later checkpoints. Verify the owner’s M2 decision before assuming the gate has closed.

## Revisit when

PR #8 advances beyond `ddf9fec`; real operator evaluation produces disorientation, wrong-cell placement or inability to close/revisit courtyard; repeatable hardware/browser frame-stall cause emerges; or the owner explicitly authorizes the M2 acceptance decision or next milestone.
