<div align="center">

# Pillars Cloud

**English** · [中文](https://github.com/pillars-infra/.github/blob/main/profile/README.zh.md)

[![RE8CH native receipt](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-native.json)](https://github.com/pillars-infra/network-gitops#customer-deployments)
[![Contract validation](https://github.com/pillars-infra/network-gitops/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/pillars-infra/network-gitops/actions/workflows/validate.yml?query=branch%3Amain)

</div>

Open-source infrastructure for clusters you own. Bring your own cluster identity, configuration and artifact storage. Every product runs independently; customers such as RE8CH use the same releases as everyone else.

**[Explore Pillars](https://pillars-infra.github.io/.github/) · [Install Pillars Network](https://pillars-infra.github.io/network-gitops/#start) · [Verified candidate and installation command](https://github.com/pillars-infra/network-gitops/releases/tag/installer-v0.1.0-candidate.6)**

| Product | Owns | Source and releases |
| --- | --- | --- |
| **Network GitOps** | Installation, dependency ordering, identity retention, reconcile and server-side apply | [Source](https://github.com/pillars-infra/network-gitops) · [Installer releases](https://github.com/pillars-infra/network-gitops/releases) |
| **PublicEdge** · `edgectl` | Public service intent, DNS authority and its native management API | [Source](https://github.com/pillars-infra/public-edge-manager) · [Releases](https://github.com/pillars-infra/public-edge-manager/releases) |
| **Advanced Fabric** · `fabricctl` | Fabric observation, configuration and its native management API | [Source](https://github.com/pillars-infra/advanced-fabrics-core) · [Releases](https://github.com/pillars-infra/advanced-fabrics-core/releases) |
| **AmongClusters** · `among` | Cluster enrollment, private federation and its native management API | [Source](https://github.com/pillars-infra/among-clusters) · [Releases](https://github.com/pillars-infra/among-clusters/releases) |

Each component maintains its own API, CLI, charts and release artifacts. Network GitOps consumes pinned results and owns its installation and reconciliation layer. Customer platforms request delivery through this product boundary; they do not become another writer of its managed resources.

### Customers

| Customer | Products | Last successful native apply | Usage |
| --- | --- | --- | --- |
| **RE8CH** | Network GitOps, PublicEdge, Advanced Fabric, AmongClusters | [![RE8CH native receipt](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-native.json)](https://github.com/pillars-infra/network-gitops#customer-deployments) | [![RE8CH usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-usage.json)](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md) |
| **Atlantic** | Network GitOps, AmongClusters, PublicEdge (authority DNS, native API, UDP transit) | [![Atlantic native receipt](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic-native.json)](https://github.com/pillars-infra/network-gitops#customer-deployments) | [![Atlantic usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic-usage.json)](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md) |

<details>
<summary>Migration history</summary>

| Customer | Legacy delivery |
| --- | --- |
| **RE8CH** | [![re8ch legacy delivery](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-delivery.json)](https://github.com/pillars-infra/network-gitops/actions/workflows/networking-reconcile.yml) |
| **Atlantic** | [![atlantic legacy delivery](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic-delivery.json)](https://github.com/pillars-infra/network-gitops/actions/workflows/networking-reconcile.yml) |

</details>

The native column records the last successful apply. Later attempts and current workload health are not inferred from that success.

Native badges come from the released Rust installer's actual successful reconcile declaration, using the compiled release/source version and original observation hour. The independent reporting identity cannot write cluster resources. Re-reading an old record cannot refresh a stale success. Missing or disabled reporting stays explicit. The usage summary is [opt-in and allowlisted](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md). Legacy Actions delivery outcomes remain separately visible; they are not installation status.

[Read the customer receipts](https://pillars-infra.github.io/network-gitops/#customers). An applied receipt does not prove all workloads ready, every component upgraded or consumer traffic accepted. Atlantic has independently verified PublicEdge authoritative DNS, its native management API and UDP transit, including CLI configuration and preservation across native reconcile. This scoped acceptance does not establish dynamic health-based DNS selection, shared-domain authorization or Fabric installation.

[Build and API validation status](https://pillars-infra.github.io/network-gitops/#status) distinguishes build results, API contract testing, Artifact Hub indexing and scoped runtime evidence. A passing workflow is not a claim that every customer cluster is healthy.

The current candidate installs into an existing Kubernetes cluster. Its local installer UI handles private cluster credentials; GitHub Pages is a public discovery and configuration surface. SSH server provisioning and production multi-tenant installer authentication are not included. Fabric starts in observation mode and PublicEdge starts without business services.
