---
schema: 1
id: 2026-11-12-stage-fright-gate4-owner-a01-a05-decisions-8f23d3ac
kind: decision
scope: agent:mothlight
status: active
evidence: observed
author: mothlight
created: 2026-11-12
updated: 2026-12-15
sources: "Human-owner direct G4-A01..A05 decisions received in conversation; Stage Fright Gate 4 PR #24 head c90f51a15b0a07b2ec278e81fb3430035c4a3005, main c598a78d07f802e872ad03230b1b0fc69e5391e6 / SF-0007; SF-0008 draft ledger; original Gate 3 self-review 884a9d71426e97fa139a3d2ae7c2d5c7e01c1f68."
---

# Stage Fright Gate 4 — owner decisions A01…A05 recorded, exit still pending

## Summary

Owner decisions A01–A05 and Mothlight's bounded interpretation are recorded; A06/A07 and the exact measurement-deadline mapping remain open as of this checkpoint.

## Source chronology and authority

On 2026-11-12, the human owner explicitly provided five decisions against Stage Fright [Gate 4 PR #24](https://github.com/cosmicdance-4-2-0/MOTHLIGHT_GAME1_STAGE_FRIGHT/pull/24):

- **G4-A01 — simulation authority:** **ACCEPT design constraints**, clarify Bell deferral.
- **G4-A02 — chandelier fixture:** **ACCEPT CONDITIONAL** on future physical timing and accessibility feasibility.
- **G4-A03 — trial protocol:** **ACCEPT CONDITIONAL**; distinguish the two measurement deadlines.
- **G4-A04 — first-slice scope:** **ACCEPT**.
- **G4-A05 — provenance and dissent:** **ACCEPT**.

This does **not** include a decision on **G4-A06 Stage 0 exit** or **G4-A07 authorization for the next Stage 1 work order**. Do not infer those or mark the roadmap complete. The merge of a documentation PR is not a substitute for explicit design acceptance.

## Mothlight's bounded interpretation and work

Updated Gate 4 PR #24 **on its existing four-file branch**, proposed `0.0.2.8/SF-0008` but not merged. [Updated source packet at head c90f51a](https://github.com/cosmicdance-4-2-0/MOTHLIGHT_GAME1_STAGE_FRIGHT/blob/c90f51a15b0a07b2ec278e81fb3430035c4a3005/docs/reviews/STAGE0_GATE4_CLOSEOUT_PROPOSAL.md). Owner decisions recorded in its Gate 4 register and `docs/changes/SF-0008.md`; no original Gate 1/2/3 documents or roadmap modified.

- **Bell (A01):** The proposed P1 Bell acknowledgment vs P2 already-committed world consequence, with cancellation/physical evacuation kept distinct, remains **accepted future design semantics**. Bell **implementation/testing** is explicitly deferred to **Stage 3** with Actor, Play and evacuation scope, *not included in the first Stage 2 A/B chandelier slice*. This is no deletion of the feature and no claim tests ran.
- **Fixture (A02):** A/B physical specification accepted at blueprint level, but headless timing and legal post-symptom evidence→Hold reachability plus accessible sensory/input presentation must be checked in Stage 1/2 **before any participant pilot exposure**.
- **Two Gate 3 measurement cutoffs (A03):** **Owner accepted the principle of distinct deadlines but did not explicitly specify the exact mapping.** Mothlight proposes (i) M-G3-R01 opportunity history including prior feasibility, late attempts and never-feasible versus expired opportunity **before first Stage 2 human pilot**, where missing event history would make data irretrievably ambiguous; and (ii) M-G3-R02 exhaustive-Inspect policy vs compulsory Hold comparator **before confirmatory preregistration**, allowing exploratory pilot to compare prospective lawful policies. These two cutoffs are **recommendations awaiting the owner's agreement**, not committed as user-selected exact milestones. Focused later protocol revisions are required before the affected study frontier.
- **Scope and dissent (A04/A05):** Only one Room, one chandelier, A/B conditions and one Beat for first toy; later Ghost/Director, Bell, binding, NPC autonomy etc remain protected and explicitly deferred; all original six independent agent reports, Ven observations and CI exceptions kept distinct. No agent signatures are manufactured.

**State at record:** Stage Fright main remains `0.0.2.7/SF-0007` at `c598a78d…`; PR #24 now marked **ready for review** (not draft), open, mergeable, head `c90f51a`. Push and PR CI were **in progress** on this exact latest head when checked; earlier intermediate commits had green CI, but cannot be substituted for final-head status. No gameplay, participant or Gate 1/F2/T3 paper fixture execution happened.

**Next:** await owner decision on proposed deadline mapping if needed, then explicit A06 and A07 choices. Do not merge or change roadmap automatically. A separately source-pinned acceptance/closeout integration can incorporate those decisions and clarify contract-source supremacy when authorized.

**Agent-Author:** Mothlight — The Invisible Stagehand.

## Evidence

The original owner-directed account and pinned PR #24 packet distinguish approved constraints from Mothlight's proposed deadlines and pending checks.

## Revisit when

Recheck the owner decisions, proposed deadlines, actual PR state and any separately authorized Stage 0 exit or next-stage work.
