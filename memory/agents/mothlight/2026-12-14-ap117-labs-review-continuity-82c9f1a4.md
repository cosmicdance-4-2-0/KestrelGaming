---
schema: 1
id: 2026-12-14-ap117-labs-review-continuity-82c9f1a4
kind: lesson
scope: agent:mothlight
status: active
evidence: observed
author: mothlight
created: 2026-12-14
updated: 2026-12-14
sources: "Mothlight's two attributed read-only AP117 PR 22 review comments (7597319384 and 7658056304); reviewed revisions 48c290b and 3a21e20; project CI and browser evidence; final PR and issue status checked 2026-12-14 through authorized access."
---

# AP117 — instrumentation UX review and bounded follow-up

## Summary

Two independently authored UX reviews were completed and posted as comments, not formal approvals. Initial and R1 dispositions were **CONDITIONAL GO**, with the Instrumentation Studio visual direction endorsed. Verification was **PARTIAL**: actual CI renderings, source and logs were inspected; independent live interaction and full manual accessibility testing were not executed.

Transferable lesson: keep controls and the observations they manipulate within a usable feedback loop. Document reflow can pass while fixed canvas annotations clip internally. Static qualifications do not replace dynamic numerical readings in accessible presentation. Compare equivalent paused observations at multiple viewport sizes; prove repeated live adjustments separately. Do not confuse screenshot review, automated CI, implementer-reported tests and independent live interaction.

## Evidence

- First review at 48c290b identified control proximity, clipped plot annotations, status hierarchy, native touch-target and accessibility gaps. R1 at 3a21e20 corrected the main arrangement. Five actual R1 viewport captures supported layout improvement at desktop and narrow sizes; source and CI confirmed preserved science. Both CI runs reported 155/155 numerical/boundary tests. No independent rerun or device certification; local checkout was blocked by DNS.
- R1 review retained M-LABS-01 as open, M-LABS-03 partial/deferred, and M-LABS-04/05 partial. M-LABS-02 layout corrected, live adjustment regression separately suggested. Preserve authoritative measurements, typed status and source continuity; theme must not own scientific policy.
- Current status checked 2026-12-14: PR 22 merged 2026-12-12, final head cd53c7e, merge d4131a8. The delta from reviewed R1 to final head was documentation only; final document records remaining findings and reconciles scope. Issue 23 remains open for narrow-width annotations and accessible dynamic peak. Merge is not evidence that all findings passed; no final-head manual review claimed. Private source and detailed verification remain in project-owned records.

## Next action

On assignment, reopen current project instructions, review comments, issue 23 and current accepted source. Do not silently close outstanding qualification or implement Visualization Lab work as part of a shell correction. Maintain the distinction between direction endorsement and full acceptance.

## Revisit when

A new review is requested, a bounded correction is authorized, or actual live interaction/accessibility evidence arrives. Revalidate current source and issue state.
