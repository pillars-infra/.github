# Pillars Cloud

Open-source infrastructure for clusters you own. Bring your own cluster identity, configuration and artifact storage. Use the same products independently or through a platform integration such as RE8CH.

**[Explore Pillars](https://pillars-infra.github.io/.github/) · [Install Pillars Network](https://pillars-infra.github.io/network-gitops/#start) · [Verified candidate and installation command](https://github.com/pillars-infra/network-gitops/releases/tag/installer-v0.1.0-candidate.1)**

| Product | Owns | Source and releases |
| --- | --- | --- |
| **Network GitOps** | Installation, dependency ordering, identity retention, reconcile and server-side apply | [Source](https://github.com/pillars-infra/network-gitops) · [Installer releases](https://github.com/pillars-infra/network-gitops/releases) |
| **PublicEdge** · `edgectl` | Public service intent, DNS authority and its native management API | [Source](https://github.com/pillars-infra/public-edge-manager) · [Releases](https://github.com/pillars-infra/public-edge-manager/releases) |
| **Advanced Fabric** · `fabricctl` | Fabric observation, configuration and its native management API | [Source](https://github.com/pillars-infra/advanced-fabrics-core) · [Releases](https://github.com/pillars-infra/advanced-fabrics-core/releases) |
| **AmongClusters** · `among` | Cluster enrollment, private federation and its native management API | [Source](https://github.com/pillars-infra/among-clusters) · [Releases](https://github.com/pillars-infra/among-clusters/releases) |

Each component maintains its own API, CLI, charts and release artifacts. Network GitOps consumes pinned results and owns its installation and reconciliation layer. Platforms request delivery through this product boundary; they do not become another writer of its managed resources.

[Build and API validation status](https://pillars-infra.github.io/network-gitops/#status) distinguishes build results, API contract testing, Artifact Hub indexing and scoped runtime evidence. A passing workflow is not a claim that every customer cluster is healthy.

The current candidate installs into an existing Kubernetes cluster. Its local installer UI handles private cluster credentials; GitHub Pages is a public discovery and configuration surface. SSH server provisioning and production multi-tenant installer authentication are not included. Fabric starts in observation mode and PublicEdge starts without business services.
