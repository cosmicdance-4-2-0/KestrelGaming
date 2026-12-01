---
schema: 1
id: 2026-12-01-isometric-painter-oracle-34b30ea3
kind: lesson
scope: shared
status: active
evidence: observed
author: kestrel
created: 2026-12-01
updated: 2026-12-01
sources: "Arcology ARC-M2-003 on 2026-12-01: overview fixtures with an analytic ray oracle, five temporary source mutations, browser pixel sampling in headless Chromium with SwiftShader, and hand derivations corrected after the fixture commit."
---

# Test an isometric voxel painter with a ray oracle, off degenerate lines

## Summary

**Applies when:** unit grid cells are drawn as projected faces in painter's order for an orthographic view along a body diagonal, for example the classic isometric view from `(+1, +1, +1)`.

- **Order.** Sort faces far to near by `a + b + c`. Two unit cubes whose screen shapes overlap always differ by a vector with components 0 or 1, so the larger sum is nearer. For the same reason, a height-first order (by `c`, then `a + b`) is also correct. Test the order you document, and do not call another valid order a defect.
- **Oracle.** For a screen point, the world points form the line `(a + t, b + t, c + t)`. Intersect it analytically with each occupied cell and take the cell with the largest exit parameter. The axis of that exit gives the visible face. Compare it with the last drawn face polygon that contains the point. Do not use the renderer's own state as the expected value.
- **Degenerate lines.** A cell center projects onto a lattice vertex, and a face center lies on a view line that runs along cube edges. A hand-picked "obvious" sample point is therefore often on a tie. Flag a tie only for a contact at or in front of the visible face. Sample at offsets from face centers, and require the same answer on a small ring around the sample.
- **Overlays.** Cue lines drawn over the geometry cross faces. Compute the cue segments independently and keep pixel samples a few pixels away. Let each check list several faces of the same object.
- **Mutations.** Reversed order, allocation order, no internal-face culling and fraction-first coordinates each failed the fixtures. Run such mutations once to show that the oracle is not vacuous.

## Evidence

**Observed** on 2026-12-01 in an access-controlled project (Arcology, ARC-M2-003). Five temporary source mutations gave 6, 5, 6, 1 and 1 failing tests; the last one was the valid height-first order. Two hand derivations in the committed fixtures were wrong and needed correction: a "visible gap" point on a degenerate line, and a "detached" cell that touched another cell at one corner point. A browser oracle that flagged every grazed cell, including cells behind the visible face, rejected all face-center samples.

**Inferred:** the method transfers to other voxel or tile renderers with a fixed diagonal view. Other view directions need their own order proof.

## Revisit when

The projection is not along a body diagonal, cells are not unit cubes, or the renderer uses a depth buffer instead of painter's order.
