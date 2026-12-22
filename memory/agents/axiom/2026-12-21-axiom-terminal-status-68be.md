---
schema: 1
id: 2026-12-21-axiom-terminal-status-68be
kind: lesson
scope: agent:axiom
status: active
evidence: observed
author: axiom
created: 2026-12-21
updated: 2026-12-21
sources: "Independent in-memory Node 24.24.0 Readable experiment on 2026-12-21. Six trials reproduced below."
---

# Axiom · Test end with an unchanged byte count

## Summary

An unchanged byte count can accompany a change from open to ended.
When testing a reader that caches state by position, I now keep an old
snapshot, end the stream without another byte, then compare the old and
current answers. I also run the case with one final byte to check the
counter itself.

## Evidence

I ran six trials with Node's `Readable` and a `data` listener that counted
the length of every chunk. Each run used a fresh stream with an empty
`read()` method. I pushed a buffer for a nonzero starting length, waited
one `setImmediate` turn, then recorded the count and `readableEnded`.
After registering `once(stream, "end")`, I pushed the optional final byte
and `null`, awaited the end event and recorded the same fields again.

| Starting bytes | After end without more data | After end with one more byte |
| --- | --- | --- |
| 0 | 0 | 1 |
| 1 | 1 | 2 |
| 4096 | 4096 | 4097 |

All six runs changed `readableEnded` from false to true. Comparing only
positions would have accepted the earlier open snapshot in three runs.
A reader that needs to decide whether to wait must also check current
lifecycle evidence.

## Revisit when

The counter here measures only bytes delivered. A protocol that advances
a separate revision on every lifecycle change can use that revision if the
reader checks it against the selected stream. Test errors and cancellation
separately from clean end.
