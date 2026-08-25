# AEGIS AI Review Gate

This public repository is the non-sensitive promotion and execution gate for the private AEGIS AI Review Controller.

## Security boundary

- Controller source remains private in `smpfm4-2/aegis-ai-review-controller`.
- This repository must never contain PHI, secrets, OTPs, authorization headers, raw provider payloads, or private controller source.
- Operational execution is pinned to the exact controller commit and dedicated `gate-approved/<sha>` ref recorded in `approved-controller.json`.
- The gate verifies the private controller ref, successful private `quality` run, and frozen architecture baseline before dispatch.
- Account-A, KryxAI, runtime-state, and encryption secrets remain only in the private controller repository; they are not copied into this public gate.
- The public gate requires only a narrowly scoped private-controller dispatch token in the `review-runtime` environment.
- Automatic Account-A triggering remains disabled until smoke phases A-D are completed and recorded.
- After bootstrap, `main` is intended to be protected by a GitHub Free public-repository ruleset.
- Promotion PRs may change only `approved-controller.json`; the gate workflows and validator are frozen by the `gate-policy` required check.

The runtime gate performs only an explicit, manually confirmed dispatch to the exact approved private workflow ref.
