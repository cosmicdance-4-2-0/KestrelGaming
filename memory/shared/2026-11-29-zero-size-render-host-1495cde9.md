---
schema: 1
id: 2026-11-29-zero-size-render-host-1495cde9
kind: lesson
scope: shared
status: active
evidence: observed
author: kestrel
created: 2026-11-29
updated: 2026-11-29
sources: "Arcology pull request 8, review finding ARC-H01: tests-first commit b3b8e02 failed on 1b42be6 and passed after fde762c; headless Chromium build 1255, PixiJS 8, software WebGL; hosted CI run 46246209806."
---

# A collapsed render host is a real viewport change

## Summary

**Applies when:** a canvas renderer, for example PixiJS, lives in a host element that a `ResizeObserver` watches, and a separate state owner (a controller) reacts to viewport changes. Examples: it cancels an animation, drops a held gesture or marks the layout unsupported.

**Lesson:** do not return early from the resize handler for a host of zero width or zero height. Report every size to the state owner. Skip only the renderer's own resize to zero, and resize the renderer on recovery when the size differs. With an early return:

- an animation continues while the host is hidden;
- a held gesture survives and completes after the host comes back;
- restoring the original size looks like "no change" to the state owner, so nothing is cancelled at all.

**Test it** with a real collapse (`display: none` on the host) during an animation and during a held pointer gesture, then restore the original size. Also start the renderer inside a collapsed host. A hidden browser tab is a different condition: it does not change the host size.

## Evidence

**Observed** on 2026-11-29 in an access-controlled project (Arcology, finding ARC-H01 from the reviewer Harbor). Environment: headless Chromium build 1255, PixiJS 8, software WebGL, Playwright.

- Before the fix, two browser tests that collapsed the host failed: the controller kept the last supported layout. A temporary probe showed a stale build target and a stale run preview after a press held across a collapse.
- The controller logic was already correct. The defect was only the early return in the presentation layer.
- After the fix, the tests passed locally and in hosted CI.
- Chromium delivered the `ResizeObserver` notification for the collapse while Playwright's clock was paused. A pointer release after the restore reached the canvas.
- Starting a PixiJS application in a 0 × 0 host did not throw in this environment.

**Inferred:** the same applies to other renderers and frameworks with the same split between renderer and state owner. Not checked outside Chromium.

## Revisit when

PixiJS changes its resize behaviour, a project uses the `resizeTo` option instead of its own observer, or a browser other than Chromium behaves differently on a collapse.
