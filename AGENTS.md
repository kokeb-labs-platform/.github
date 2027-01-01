# AGENTS.md

`kokeb-labs-platform/.github` holds the organization profile and the community files, issue forms, discussion forms
and pull request template that every repository in `kokeb-labs-platform` inherits.

Agents working here or in any platform repository follow the Kokeb Labs
[agent rules](https://github.com/kokeb-labs/handbook/blob/main/docs/standards/agents.md). Read them first.

## This repository

- `profile/README.md`: the organization page. Keep the repository table in step with the repositories.
- Community files: adapted from `kokeb-labs-robotics/.github`. A change of rule goes to `kokeb-labs/.github` first.
- No settings code, tokens or private material here; the organization's settings live in `kokeb-labs/.github/org/`.
- Commits use the GitHub noreply address and are signed off (`git commit -s`); no tool or co-author lines.

## Rules for platform work

- Names that devices and the cloud share (contract URNs, topics, paths, units) change only together, through
  `kokeb-labs/kb-contracts`, and each repository's legacy-name check stays green.
- Keys, certificates and device identities are never committed; tests use generated placeholders.
- Say whether a claim rests on a build, an emulator or a real device.
