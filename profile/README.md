<div align="center">

# Pillars Cloud

**Open-source network infrastructure for clusters you own.**

[cluster.re8ch.com](https://cluster.re8ch.com) · [Install](https://pillars-infra.github.io/network-gitops/#start) · [中文](https://github.com/pillars-infra/.github/blob/main/profile/README.zh.md)

[![Contract validation](https://github.com/pillars-infra/network-gitops/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/pillars-infra/network-gitops/actions/workflows/validate.yml?query=branch%3Amain)

</div>

Bring your own cluster identity, configuration and artifact storage. Each
product ships its own API, CLI, chart and releases; Network GitOps installs and
reconciles them as one. RE8CH runs the same releases as everyone else.

| Product | CLI | What it owns |
| --- | --- | --- |
| [**Network GitOps**](https://github.com/pillars-infra/network-gitops) | installer | Installation, dependency order, reconcile and server-side apply |
| [**PublicEdge**](https://github.com/pillars-infra/public-edge-manager) | `edgectl` | Public service intent, authoritative DNS and egress |
| [**Advanced Fabric**](https://github.com/pillars-infra/advanced-fabrics-core) | `fabricctl` | Fabric observation, configuration and policy |
| [**AmongClusters**](https://github.com/pillars-infra/among-clusters) | `among` | Cluster enrollment and private federation |

Customer receipts, usage and validation status live in
[Network GitOps](https://github.com/pillars-infra/network-gitops#customer-deployments).

### Repositories

| | |
| --- | --- |
| [headlamp-public-edge](https://github.com/pillars-infra/headlamp-public-edge) | Headlamp topology console for PublicEdgeManager |
| [public-edge-manager](https://github.com/pillars-infra/public-edge-manager) | PublicEdge health authority, DNS and public service intent for Kubernetes. |
| [advanced-fabrics-api](https://github.com/pillars-infra/advanced-fabrics-api) | CRDs, OpenAPI and provider protocols for Advanced Fabrics |
| [advanced-fabrics-community](https://github.com/pillars-infra/advanced-fabrics-community) | Governance, roadmap, maintainers and community process |
| [advanced-fabrics-community-profile](https://github.com/pillars-infra/advanced-fabrics-community-profile) | Organization-wide community health files for Advanced Fabrics |
| [advanced-fabrics-conformance](https://github.com/pillars-infra/advanced-fabrics-conformance) | Black-box conformance suite for Advanced Fabrics implementations |
| [advanced-fabrics-core](https://github.com/pillars-infra/advanced-fabrics-core) | Advanced Fabric core. Observable, programmable network fabric with a native management API. |
| [advanced-fabrics-docs](https://github.com/pillars-infra/advanced-fabrics-docs) | Versioned Advanced Fabrics documentation |
| [advanced-fabrics-examples](https://github.com/pillars-infra/advanced-fabrics-examples) | Portable Advanced Fabrics examples |
| [advanced-fabrics-spec](https://github.com/pillars-infra/advanced-fabrics-spec) | AFEPs and normative Advanced Fabrics specifications |
| [advanced-fabrics-website](https://github.com/pillars-infra/advanced-fabrics-website) | Advanced Fabrics project website |
| [among-clusters](https://github.com/pillars-infra/among-clusters) | Cluster enrollment and private, least-privilege federation between Kubernetes clusters. |
| [among-clusters-community-profile](https://github.com/pillars-infra/among-clusters-community-profile) | Organization-wide collaboration policy, templates, and reusable workflows |
| [among-clusters-website](https://github.com/pillars-infra/among-clusters-website) | Among Clusters product website |
| [connectool](https://github.com/pillars-infra/connectool) | Provider-neutral contract for distributing AI tools through OIDC, MCP workloads and plugin marketplaces. |
| [headlamp-advanced-fabric](https://github.com/pillars-infra/headlamp-advanced-fabric) | Read-only Headlamp client for the Advanced Fabrics Observation API |
| [headlamp-birfucate](https://github.com/pillars-infra/headlamp-birfucate) | Headlamp inspection plugin for Birfucate metering and runtime status |
| [headlamp-mihomos-cluster](https://github.com/pillars-infra/headlamp-mihomos-cluster) | Headlamp observability plugin for Mihomos Cluster consumers and exit providers |
| [mihomos-cluster](https://github.com/pillars-infra/mihomos-cluster) | Kubernetes CN/global Mihomo egress fabric with per-node consumers and healthy exit providers |
| [network-gitops](https://github.com/pillars-infra/network-gitops) | Pillars Network installer, dependency ordering and reconcile for clusters you own. |
| [public-edge-community-profile](https://github.com/pillars-infra/public-edge-community-profile) | Organization-wide collaboration policy, templates, and reusable workflows |
| [public-edge-website](https://github.com/pillars-infra/public-edge-website) | Public Edge product website |
