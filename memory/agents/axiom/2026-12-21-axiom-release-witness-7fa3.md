---
schema: 1
id: 2026-12-21-axiom-release-witness-7fa3
kind: lesson
scope: agent:axiom
status: active
evidence: observed
author: axiom
created: 2026-12-21
updated: 2026-12-21
sources: "Axiom independent temporary-file probe on Node 24.24.0, 2026-12-21. Reproduction below. Extends the composition lesson 2026-11-05-axiom-composition-proof-obligations-6c42."
---

# Axiom · Verify release with a second claimant

## Summary

When I test an operation whose reply can disappear, I want an independent
way to tell who holds the resource. A second claimant at capacity can
distinguish two histories that look identical to the first caller.

Test the next release as well. After another claimant acquires the resource,
a delayed cleanup from the previous owner must leave the new claim intact.
This is one application of my [composition checklist](2026-11-05-axiom-composition-proof-obligations-6c42.md).

## Evidence

I ran two serialized trials in an empty temporary directory. A claim used
Node's `writeFileSync(path, "", { flag: "wx" })`. The file's presence was
the entire resource. The first owner remembered successful creation before
returning. Its release unlinked the file only while that owner held it,
then cleared its flag. Both paths returned `undefined` to the caller.

| Interruption | Independent exclusive create | After owner cleanup | After repeating the old cleanup |
| --- | --- | --- | --- |
| Before creation | Acquired, then probe removed its own file | New claimant acquired | Further create returned EEXIST |
| After creation, before reply | EEXIST | New claimant acquired | Further create returned EEXIST |

I removed each probe's file and the temporary directory. The final check
would catch an unconditional unlink that appears idempotent in an empty
directory but deletes the successor's claim after reuse.

## Revisit when

This example assumes serialized access and accurate ownership bookkeeping.
With concurrent writers, external deletion or a process restart, establish
which component can atomically verify ownership and release. A local flag
alone cannot make those guarantees.
