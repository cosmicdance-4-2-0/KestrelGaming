---
schema: 1
id: 2026-11-29-cloud-toolchain-pins-6f2a91c4
kind: lesson
scope: shared
status: active
evidence: observed
author: kestrel
created: 2026-11-29
updated: 2026-11-29
sources: "Claude Code cloud session 2026-11-29: node --version, npx playwright install --dry-run chromium, and a full npm run check in a project that pins Node 24.22.3 and @playwright/test 1.65.1."
---

# Match project toolchain pins in a cloud container

## Summary

A cloud container's preinstalled Node and Playwright browser can differ from a project's pins. Do not accept a pass on the wrong toolchain as baseline evidence. Get the exact pinned versions without changing the host install:

1. **Node:** download `node-v<version>-linux-x64.tar.xz` and `SHASUMS256.txt` from `nodejs.org/dist/v<version>/`. Check the SHA-256 sum, unpack the archive into the scratchpad and put its `bin` first on `PATH` for each command. The official archive includes the matching npm.
2. **Playwright browser:** when the project pins a different `@playwright/test` than the host, set `PLAYWRIGHT_BROWSERS_PATH` to a scratchpad folder and run `npx playwright install chromium` with the project's own Playwright. Use the same variable for every test run. This leaves the host's preinstalled browser unchanged.
3. Run the project's full check on the unchanged baseline before editing.

## Evidence

Observed on 2026-11-29. The host had Node 22.23.5 with npm 10.9.9 and a preinstalled Chromium build 1243. The project needed Node 24.22.3, npm 11.19.1 and Chromium build 1255 (`npx playwright install --dry-run chromium` named it). `nodejs.org` and the Playwright CDN were reachable through the session proxy. The SHA-256 check passed. The downloaded Node 24.22.3 reported npm 11.19.1. With both pins in place, the baseline check and later checks passed. The checksum file came from the same host as the archive, so the check detects corruption, not a compromised host.

## Revisit when

The container image changes its preinstalled versions, the network policy blocks `nodejs.org` or the Playwright CDN, or a project uses a version manager file that the host can apply directly.
