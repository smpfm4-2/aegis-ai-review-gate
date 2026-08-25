# AEGIS AI Review Gate

This public repository is the non-sensitive promotion and execution gate for the private AEGIS AI Review Controller.

## Security boundary

- Controller source remains private in `smpfm4-2/aegis-ai-review-controller`.
- This repository must never contain PHI, secrets, OTPs, authorization headers, raw provider payloads, or private controller source.
- Operational execution is pinned to the exact controller commit recorded in `approved-controller.json`.
- Automatic Account-A triggering remains disabled until smoke phases A-D are completed and recorded.
- After bootstrap, `main` is intended to be protected by a GitHub Free public-repository ruleset.
- Promotion PRs may change only `approved-controller.json`; the gate workflows and validator are frozen by the `gate-policy` required check.

The runtime workflow uses environment secrets only after an explicit manual dispatch from protected `main`.
