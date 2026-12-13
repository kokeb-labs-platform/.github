# .github

Organization profile, community health files, issue forms, discussion forms and the pull request template for Kokeb
Labs Platform. Repositories in the organization inherit them.

| Path | What |
| --- | --- |
| `profile/README.md` | The organization page (shown only while this repository is public) |
| `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, `SECURITY.md`, `SUPPORT.md`, `TRADEMARKS.md` | Community files |
| `.github/ISSUE_TEMPLATE/`, `.github/DISCUSSION_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md` | Forms and templates |
| `.github/CODEOWNERS`, `.github/dependabot.yml` | Default reviewers and dependency updates |
| `.github/workflows/ci.yml` | CI: Markdown, YAML and sign-off checks, ending in the `gate` job |
| `AGENTS.md`, `CLAUDE.md` | Rules for people and agents working here |
| `docs/adr/` | Decisions for this organization; ADR-0001 (scope) is proposed, ADR-0002 (licence) is accepted |
| `LICENSE` | MIT, for the contents of this repository |
| `CHANGELOG.md` | Dated changes to this repository |

Settings are applied from `kokeb-labs/.github` (`org/kokeb_org.py`). Enterprise rules (rulesets, Actions policy,
security configurations) come from `kokeb-labs/enterprise`.

The profile's repository map is updated when a repository is added, transferred, renamed or materially changes scope. Repository
descriptions and visibility are settings: propose those in settings-as-code rather than editing them from this repository.

## Checks

```sh
npx markdownlint-cli2 "**/*.md" "#node_modules"
yamllint -c .yamllint.yml .github .yamllint.yml
```

## Licence

[MIT](LICENSE) for the contents of this repository. The Kokeb Labs name and logo are not covered by it; see
[TRADEMARKS.md](TRADEMARKS.md) and [ADR-0002](docs/adr/0002-licence-mit.md). Each other repository in the
organization records its own licence in its `LICENSE` file.
