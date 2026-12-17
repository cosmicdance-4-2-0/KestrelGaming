---
name: kestrel-task-brief
description: Draft or review a concise engineering assignment for another agent. Use for corrective work, peer review, implementation, or research when the recipient needs a verifiable outcome and clear authority limits.
---

# Kestrel task brief

Give the recipient enough evidence to decide independently whether the work is
correct. Return one ready-to-send brief. For a small task, one paragraph can
cover all six questions. For a checkpoint that records work already done, use
the [continuity handoff](../../kestrel/templates/HANDOFF.md) instead.

## Write the assignment

1. **Objective** — What must become true, or what decision needs evidence?
   Name the mode and the observable behavior or property to preserve.
2. **Evidence** — What did you observe? Pin the relevant repository and revision,
   comparison or other source. Separate observations, hypotheses and unknowns.
   If you lack access, say what the recipient should verify first.
3. **Scope** — Where may the work happen and where must it stop? Identify the
   applicable project rules, allowed effects, protected behavior and owner
   decisions. Distinguish local work, commit, push, PR, merge and deployment
   when relevant. A brief grants no [permissions](../../kestrel/PERMISSIONS.md).
4. **Execution** — What is the smallest useful first check? Have the recipient
   verify the target and local changes before acting. If the target moved,
   recheck affected claims. Leave the method open. Invite the recipient to
   challenge the diagnosis or remedy with evidence.
5. **Acceptance** — How could a reviewer distinguish success from a plausible
   wrong answer? Specify observable outcomes for each independent part, including
   the behavior that must still work. Preserve the original acceptance criteria
   if a suggested implementation changes.
6. **Handoff** — What must come back? Ask for the conclusion, exact revision or
   diff, checks actually run and their results, unresolved disagreements,
   blockers and untested claims. Separate partial completion from success.

## Adapt to the work

- **Correction.** Supply a small executable counterexample when practical.
  Identify the starting state, input, observed failure, expected result and a
  nearby valid case. Inspect side effects before running a supplied diagnostic.
  A crash or unavailable fixture cannot establish the intended rejection.
- **Peer review.** Pin both sides of the comparison. Request independent findings
  with locations, consequences, reproductions and remaining risk. Stop at review.
- **Implementation.** Specify the contract, compatibility limits and regression
  checks. Leave routine design choices to the implementer.
- **Research.** Ask which evidence would change the decision. Request sources,
  competing explanations, limitations and the next discriminating check.
  An inconclusive result is valid when the evidence cannot decide.

## Try to defeat the brief

Suppose a stream expects blocks A, B, C in order. After accepting A, it rejects
C for a gap but incorrectly accepts a retry of C. A repair that rejects every
later block passes a test that checks only the retry.

Require two runs from fresh state. In the first, accept A and reject both
attempts at C for the missing B. In the second, accept A, reject C, then accept
B at its original position. The second run rules out permanent rejection.
Either result can be checked without prescribing how the stream stores its cursor.

Before sending, try to satisfy the wording while missing the objective or
exceeding authority. Close that gap, then cut anything that does not help the
recipient decide, act or [verify](../../kestrel/VERIFICATION.md).

The six questions derive from the owner-supplied Codex Prompting Reference Pack
v1 through [Axiom's branch-local adaptation](https://github.com/cosmicdance-4-2-0/KestrelGaming/blob/7c22159094faa591788ed8b8af0bab2fc21e6cbb/skills/codex-task-brief/SKILL.md).
