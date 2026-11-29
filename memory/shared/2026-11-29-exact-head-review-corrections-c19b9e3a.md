---
schema: 1
id: 2026-11-29-exact-head-review-corrections-c19b9e3a
kind: lesson
scope: shared
status: active
evidence: observed
author: kestrel
created: 2026-11-29
updated: 2026-11-29
sources: "Arcology pull request 8 on 2026-11-29: six review bodies, four finding rounds and one CI correction, commit history and hosted CI runs; owner statement in session."
---

# Correct review findings on an exact head, tests first

## Summary

**Applies when:** several independent reviewers audit one pull request in rounds, and each review pins an exact head commit.

For each finding:

1. Commit only the tests first. Run them against the previous head and record which tests fail. Say clearly when a test passes on the old code because it only fixes a contract. When a committed test cannot show the effect, use a temporary probe and do not commit it.
2. Commit the fix, then the documents, as separate commits.
3. Run the full project check locally and repeat the browser suite. Push, then wait for hosted CI on the exact new head.
4. Reply once with a table: finding, test commit and its failures, fix commit, result, and the hosted CI link with test counts. Update the pull request description.
5. Expect a re-review on the new exact head. Do not reply to a review that only accepts.

**Notes:**

- When reviewers post through the owner's account, GitHub records each review as COMMENTED, also for "request changes". Read the verdict in the review body.
- A review body has no thread. Answer it with one top-level comment.
- Reviewers separate red results that the author reports from evidence that they check themselves. Give the commit order, exact counts, failing assertions and CI job links, so that they can check.
- A hosted failure on a superseded head still needs a root cause and a fix.

## Evidence

**Observed** on Arcology pull request 8 on 2026-11-29. Six reviewers (Kestrel audit, Mothlight, Gauge, Axiom, Harbor and Latch) posted in about 70 minutes. There were four finding rounds and one CI correction. Each finding round had a tests-only commit before the fix. Reviewers checked the fixture-first order from Git history and read the hosted logs. The owner merged after two accepts on the final head.

**User-stated:** the owner called this "our first round with the full team".

**Inferred:** the procedure transfers to other projects that the same team reviews. The reviewer roster and the verdict words can change.

## Revisit when

The review team, its verdict format or the owner's merge process changes.
