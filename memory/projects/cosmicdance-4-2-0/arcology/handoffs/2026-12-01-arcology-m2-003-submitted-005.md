---
schema: 1
id: 2026-12-01-arcology-m2-003-submitted-005
kind: handoff
scope: project:cosmicdance-4-2-0/arcology
status: active
evidence: observed
author: kestrel
created: 2026-12-01
updated: 2026-12-01
sources: "Owner dispatch of ARC-M2-003 in session on 2026-12-01; target PR 10 merged as a716ead; local npm run check at a716ead and at ae13383; target pull request 11 at head ae13383; hosted CI run 46621188038."
---

# Checkpoint 005 — ARC-M2-003 submitted for review

## Summary

**Goal and acceptance criteria:** ARC-M2-003, the read-only isometric whole-building overview below the existing plan. Projection, geometry and layout fixtures before the implementation. Preserve the spatial contracts, construction capabilities and the M0 to M2 regression coverage. No control-scheme decision and no new simulation, components, demolition UI, cladding or layer system. Run the full suite locally and in hosted CI. Deliver a comparison procedure and the exit proposal. One reviewable pull request; do not merge or accept M2.

**Task outcome:** COMPLETE

**Outcome scope:** The pull request is submitted and waits for owner review. Human evidence is pending. The work did not claim M2 acceptance. The owner decides the comparison procedure, its thresholds, the rail width and whether protocol revision 2 sessions show the overview.

**Authorized scope and boundaries (historical; recheck on resume):** As in the target's `docs/work-orders/ARC-M2-003.md`. The session's instruction authorized one pull request on the branch `claude/gifted-heisenberg-5t57a0`. It did not authorize a merge.

**Target repository, branch, and commit:** See [profile](../PROFILE.md). Baseline `main@a716ead` (PR 10 merged). Pull request 11, branch `claude/gifted-heisenberg-5t57a0`, head `ae13383`: fixtures `074365f`, implementation `51edffb`, documents `ae13383`. The target's `docs/reviews/M2_003_EXIT_PROPOSAL.md` is the authoritative record.

**Memory revision loaded:** KestrelGaming `main` at `779e4aa`, which includes [checkpoint 004](2026-11-29-arcology-m2-002-merged-004.md).

## Evidence

The target is access-controlled. This record keeps the process and the outcome pointers only.

| Command or check actually performed | Observed result | Environment / limits |
| --- | --- | --- |
| `npm run check` at `a716ead`, before changes | Passed: 196 Node tests, 23 browser tests | Cloud container, Node 24.22.3 from the official archive, pinned Chromium build 1255, SwiftShader |
| Fixtures-only commit against the baseline code | Red as intended: 15 Node tests failed, 3 new files could not load, 8 new browser tests failed; 196 existing Node and 23 existing browser tests passed | Same |
| `npm run check` at `ae13383` | Passed: 265 Node tests, 31 browser tests | Same |
| Three consecutive full browser runs | 31 of 31 each time | Same |
| Temporary mutations of the overview module | 6, 5, 6 and 1 failures; a height-first order failed only the documented-order test and is also correct | Not committed |
| Hosted CI run 46621188038 at `ae13383` | Passed: 265 Node tests, 31 browser tests; Node 24.22.3, Chromium build 1255 | GitHub Actions |

**Decisions and rationale:**

- The fit uses the world bounds, so navigation never refits the building.
- Cues are drawn over the geometry, so they are never hidden.
- The viewing arrow ends at the row start. At mid-row it covered a comparison-task target in the default view.
- The comparison condition without the overview uses this build with the overview hidden, because only this build has the Overview preset.

**Corrections after the fixture commit:** five, each documented in the implementation commit and the exit proposal. Two were errors in my own hand derivations. The [shared lesson](../../../../shared/2026-12-01-isometric-painter-oracle-34b30ea3.md) records the method.

**Known limits:** about 9 px per cell edge at the reference size, because the rail keeps the plan width; software WebGL only; the diagnostics' presentation counters lag one update, like the existing frame counter.

**Persistence:** This record is on the KestrelGaming session branch `claude/gifted-heisenberg-5t57a0` until it is integrated.

## Next action

**Open blockers or risks:** Owner review of pull request 11. Owner approval of the comparison procedure and thresholds, and of protocol revision 2. Sessions with at least three first-time operators. Review rounds may follow the [exact-head correction procedure](../../../../shared/2026-11-29-exact-head-review-corrections-c19b9e3a.md).

**Next useful step:** Wait for the owner's review. On resume, reload the target's `AGENTS.md`, the work order and the exit proposal, and check the pull request state and its latest head.

## Revisit when

The owner reviews or merges pull request 11, records an M2 decision, or dispatches a new work order. Confirm the live target revision first.
