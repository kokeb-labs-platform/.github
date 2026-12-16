# Changelog

All notable changes to this repository. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). This
repository is not versioned or released; entries are dated.

## Unreleased

### Changed

- Organization page reworked to the Drivers page's standard: what lives here, where to start, and a platform figure
  in light, dark and phone versions (2026-12-16).

### Added

- `profile/img/` platform figures, drawn by `tools/platform_figures.py` (2026-12-16).
- Organization profile, community files, issue and discussion forms, pull request template, CODEOWNERS and
  Dependabot for GitHub Actions, adapted from `kokeb-labs-robotics/.github` (2026-12-13).
- CI with a `gate` job (Markdown, YAML, DCO), lint configuration, `.gitattributes`.
- `docs/adr/` with ADR-0001, organisation scope (proposed), and ADR-0002, licence MIT (accepted).
- Agent rules for platform work: shared device-cloud names change only through `kokeb-labs/kb-contracts`.
