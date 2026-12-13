# ADR-0002: MIT licence for the organization's community repository

- Status: **accepted** (owner decision, 2026-12-12)
- Date: 2026-12-12
- Affects: [LICENSE](../../LICENSE), [README.md](../../README.md), [TRADEMARKS.md](../../TRADEMARKS.md)

## Context

This repository holds text only: the organization profile, community files, issue and discussion forms, a pull
request template, a CI workflow and decision records. It is intended to become public so the profile shows. An audit
found no third-party code, fonts, images or generated files in it. The brand mark shown on the profile is loaded from
[`kokeb-labs/.github`](https://github.com/kokeb-labs/.github); no brand file is stored here. The community files are
adapted from `kokeb-labs-boards/.github`, which is MIT.

## Decision

The contents of this repository are MIT licensed, with the holder wording used across Kokeb Labs: "Copyright (c) 2026
The Kokeb Labs Authors". The text is the same as in `kokeb-labs-boards/.github` and `kokeb-labs/ci-tools`.

- No `NOTICE` or REUSE metadata: nothing here needs attribution to others.
- No SPDX headers: there is no shipped code, and the handbook requires them for source files only.
- The **Kokeb Labs** name and logos are not licensed; [TRADEMARKS.md](../../TRADEMARKS.md) says how they may be used.
- This decision covers this repository only. Other repositories record their own licence; ones with third-party or
  unverified material are licensed only for what is clearly ours.

## Consequences

- Contributions are accepted under MIT with a DCO sign-off and no contributor licence agreement.
- The security contact address in `SECURITY.md` is the organization's published contact, as in `kokeb-labs`.
