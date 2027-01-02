# Pillars Cloud organization home

This repository maintains the [organization profile](profile/README.md) and the public [Pillars product directory](https://pillars-infra.github.io/.github/).

Start with [Pillars Network](https://pillars-infra.github.io/network-gitops/#start), or browse the [installer releases](https://github.com/pillars-infra/network-gitops/releases). What others can use, and how to ask for help: [Services and support](SUPPORT.md). Components publish their own APIs and artifacts in their own repositories; this repository publishes no runtime product binaries.

The static site does not receive kubeconfigs, SSH keys, tokens or server certificates. Local installation and operational APIs run in the customer's environment.

Preview locally: `python3 -m http.server 5207 --directory site`.
