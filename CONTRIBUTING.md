# Contributing to Pillars Cloud · 貢獻指南

This is the default guide for every repository in the pillars-infra
organization. A repository's own `CONTRIBUTING.md` takes precedence where it
adds stricter rules (for example Advanced Fabric's DCO and AFEP requirements).

## Before you start

- Questions and ideas go to [Discussions](https://github.com/pillars-infra/network-gitops/discussions) first; an issue is for a concrete, reproducible problem or an accepted piece of work.
- Security problems never go in a public issue or pull request; see [SECURITY.md](https://github.com/pillars-infra/.github/blob/main/SECURITY.md).
- For a change to a public contract (an API, CRD, chart value, CLI flag or release artifact), open a discussion or issue before writing code so the compatibility impact is agreed first.

## Pull requests

- Keep one behavioral change per pull request, with tests for that behavior.
- Describe what changed, why, and how you verified it. Link the issue it resolves.
- Commits must be signed (verified) and, where the repository requires it, carry a DCO `Signed-off-by` line.
- Never commit credentials, kubeconfigs, private topology, customer identities or raw production telemetry. Public examples use documentation addresses and domains.
- CI, including the repository's security and public-boundary checks, must pass before review.

## Language

Code, commit messages and pull requests are written in English. Discussions
and issues may be written in English or Chinese (中文); a maintainer may reply
in either.

## Releases

Maintainers cut releases. Candidate and release-candidate tags are published as
pre-releases; only minor and stable releases are announced.
