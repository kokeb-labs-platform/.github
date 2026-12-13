# ADR-0001: Organisation scope

- Status: **proposed**. An owner decides; until then the scope below is a working assumption
- Date: 2026-12-13
- Affects: [profile/README.md](../../profile/README.md), the repository list in `kokeb-labs/.github` `org/repos.json`,
  `kokeb-labs/enterprise` `enterprise/orgs.json`

## Context

Until December 2026, `kokeb-labs` held both the shared base (handbook, ci-tools, templates, standards, the enterprise
settings, the root of trust) and the products being built on it (Pulsar, Nebula, product firmware). The two have
different audiences, release rhythms and access needs. The shared base keeps the `kokeb-labs` login because every
repository calls `kokeb-labs/ci-tools/...@v1`.

## Recommendation

`kokeb-labs-platform` holds the product platform:

1. **Pulsar** (`kb-pulsar`), the embedded Linux platform for the device.
2. **Nebula** (`kb-nebula`), the fleet cloud.
3. **Probe** (`kb-probe`), the device agent between them.
4. Product firmware built on `kb-core`: the applications, their HALs, the boot loader and the controller models.

What stays in `kokeb-labs`: the handbook, ci-tools, templates, `.github` defaults and standards, the enterprise
settings, design records, the device-cloud contracts and the root certificate authority. Chip drivers and generic
board support packages stay in `kokeb-labs-drivers`; board hardware stays in `kokeb-labs-boards`.

## Decision

Not made. An owner accepts, changes or rejects this note.

## Consequences

- Repositories move by transfer, one at a time, with the follow-ups listed in `kokeb-labs/enterprise`
  `docs/org-map.md`.
- Repositories here are private until an owner makes one public; each records its own licence.
