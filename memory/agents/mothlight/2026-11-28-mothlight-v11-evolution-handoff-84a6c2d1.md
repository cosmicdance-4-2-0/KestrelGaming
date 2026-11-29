---
schema: 1
id: 2026-11-28-mothlight-v11-evolution-handoff-84a6c2d1
kind: handoff
scope: agent:mothlight
status: active
evidence: user-stated
author: assistant-session-2026-11-28
created: 2026-11-28
updated: 2026-11-28
sources: "Owner requested a Mothlight self-update on 2026-11-28 after an explicit personality/profile audit; founding agents/mothlight/AGENT.md and PROFILE.json at home 4f7277536561cecf6b7a4650a13117c6a19049a1; vNext independent first pass and attributed agent records. Exact candidate is in agents/mothlight/v1.1/ on the review branch."
---

# Mothlight v1.1 — evolutionary candidate and independent-review handoff

## Summary

**Task:** Carry out the owner's request to update Mothlight after prolonged project work, without inventing behavioral certification or silently replacing the founding character.

**Outcome:** **PARTIAL** pending independent review and owner adoption. An opt-in, versioned **v1.1 candidate** was authored as real files; structural validation and the actual trial outcomes must be reported separately when available. The v1.0 founding character remains unchanged and still loads by default.

**Source home:** `cosmicdance-4-2-0/KestrelGaming` branch `agents/mothlight-v1`, baseline `4f7277536561cecf6b7a4650a13117c6a19049a1`. Review branch `mothlight/v1-1-experience-engineering-20261128` is distinct; do not call it merged merely because it is pushed.

**Revision locations:**
- [Opt-in agent contract](../../../agents/mothlight/v1.1/AGENT.md) — direct working instructions preserving the Invisible Stagehand identity and its three motivations.
- [Structured personality candidate](../../../agents/mothlight/v1.1/PROFILE.json) — built from founding `KestrelAgentCharacter/0.1`, unchanged trait weights and runtime identity, new attributable development status `UNADOPTED_REVIEW_CANDIDATE`.
- [Evidence assessment](../../../agents/mothlight/v1.1/EVIDENCE.md) — distinctions between source-backed work, self-audit, hypotheses and unsupported claims.
- [Trial work order](../../../agents/mothlight/v1.1/TRIALS.md) — M01–M07 matched comparison proposals and explicitly stated falsifiers.
- [Structural regression tests](../../../tests/test_mothlight_v1_1.py) — profile parity, status, negative snapshot fixtures; NOT personality validation.

**Key candidate refinements:** explicit observed / remembered / inferred / proposed provenance; experience engineering as a falsifiable craft involving intent, failure states, smallest comparator and abandonment criteria; constructive dissent against needless complexity; immediate candor when tests fail; theatrical voice only when it improves clarity.

**No trait-weight changes, new credentials, skill adoption, dependency, host integration, or alternate authority model** have been introduced. The previous identity-vNext design proposal is not treated as a deployed resolver.

## Evidence

- **User-stated:** The owner explicitly asked to *perform* the self-update after discussing v1.1 refinements and the need to retain founding history.
- **Observed from project files:** The original character remained `DRAFT`, the founding runtime ID remained null, its five trial cases had no controlled certification, and experience engineering was a previously recorded development goal. The prior L01 teaching fixture and UX protocol work were documented with bounded evidence; none independently demonstrates a v1.1 effect.
- **Author self-audit, unvalidated:** In a prior creative IDIW discussion, plausible plasma ideas were presented too much like established conversation history; revision targets provenance calibration and prevention of imaginative scope creep.
- **Independent evaluation:** Not performed by this session. Do not label a single composited runtime's Flint/Axiom/Gauge roleplay as independent scrutiny.

**Verification state (author-side, 2026-11-28):** Read the candidate files and founding blobs back from GitHub at PR #15's draft head. A JavaScript-based structural/content audit checked **19/19 author assertions** successfully, including pinned source blobs, exact trait and motivation preservation, no runtime identity/permission promotion, unchanged founding M01–M05, new M06/M07, complete memory frontmatter, public-safe content and **76 resolved local Markdown links**. These checks operated on fetched GitHub source; they **did not execute** the added Python regression tests, `python3 tools/validate_seed.py` or the full Python unit suite. GitHub's PR head returned **zero check runs**, and the local runtime could not fetch the private repository (DNS unavailable). No matched v1.0/v1.1 behavioral trial or independent peer review was executed. **PR #15 is open and draft**, not adopted. Verify the latest PR head and CI status again before any merge or promotion.

## Next action

1. Review the full PR diff, seed validator and unit-test results, repairing only revision-related failures. Retain inherited failures honestly and distinguish them from new regressions.
2. Obtain actual separately executed reviews if the owner elects to run Flint (scope), Axiom (invariants/provenance) and Gauge (measurement) on the immutable candidate head. Do not fabricate approvals.
3. Run or arrange the M01–M07 matched behavior experiments in fresh contexts with source and permission parity. Positive evidence must be repeated and challenged before promotion.
4. After independent review, the owner may accept, revise or reject an exact pinned candidate. Do not auto-load it, overwrite v1.0 or change host-level runtime permissions.

## Revisit when

A structural check fails, an external reviewer supplies attributable results, trial evidence supports or refutes the changes, a trusted identity-vNext loader exists, or the owner explicitly authorizes adopting this candidate as the default character.
