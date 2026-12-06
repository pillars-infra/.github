<div align="center">

# Pillars Cloud · 創生雲

**[English](#english) · [中文](#中文)**

[![RE8CH deployment](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch.json)](https://github.com/pillars-infra/network-gitops#customer-deployments--客戶部署)
[![Contract validation](https://github.com/pillars-infra/network-gitops/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/pillars-infra/network-gitops/actions/workflows/validate.yml?query=branch%3Amain)

</div>

## English

Open-source infrastructure for clusters you own. Bring your own cluster identity, configuration and artifact storage. Every product runs independently; customers such as RE8CH use the same releases as everyone else.

**[Explore Pillars](https://pillars-infra.github.io/.github/) · [Install Pillars Network](https://pillars-infra.github.io/network-gitops/#start) · [Verified candidate and installation command](https://github.com/pillars-infra/network-gitops/releases/tag/installer-v0.1.0-candidate.1)**

| Product | Owns | Source and releases |
| --- | --- | --- |
| **Network GitOps** | Installation, dependency ordering, identity retention, reconcile and server-side apply | [Source](https://github.com/pillars-infra/network-gitops) · [Installer releases](https://github.com/pillars-infra/network-gitops/releases) |
| **PublicEdge** · `edgectl` | Public service intent, DNS authority and its native management API | [Source](https://github.com/pillars-infra/public-edge-manager) · [Releases](https://github.com/pillars-infra/public-edge-manager/releases) |
| **Advanced Fabric** · `fabricctl` | Fabric observation, configuration and its native management API | [Source](https://github.com/pillars-infra/advanced-fabrics-core) · [Releases](https://github.com/pillars-infra/advanced-fabrics-core/releases) |
| **AmongClusters** · `among` | Cluster enrollment, private federation and its native management API | [Source](https://github.com/pillars-infra/among-clusters) · [Releases](https://github.com/pillars-infra/among-clusters/releases) |

Each component maintains its own API, CLI, charts and release artifacts. Network GitOps consumes pinned results and owns its installation and reconciliation layer. Customer platforms request delivery through this product boundary; they do not become another writer of its managed resources.

### Customers

| Customer | Products | Deployment status | Live usage |
| --- | --- | --- | --- |
| **RE8CH** | Network GitOps, PublicEdge, Advanced Fabric, AmongClusters | [![RE8CH deployment](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch.json)](https://github.com/pillars-infra/network-gitops#customer-deployments--客戶部署) | [![RE8CH usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-usage.json)](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md) |
| **Atlantic** | Network GitOps, AmongClusters | [![Atlantic deployment](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic.json)](https://github.com/pillars-infra/network-gitops#customer-deployments--客戶部署) | [![Atlantic usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic-usage.json)](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md) |

The badge is derived from the customer's delivery workflow in [network-gitops](https://github.com/pillars-infra/network-gitops/blob/main/customers/customers.json): `delivered`, `delivered · degraded` (all reconcile jobs passed, a gate failed), `failing` or `stale` (no run in 36 hours). It shows delivery execution, not network reachability. The usage badge comes from an opt-in, [declared report](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md) (Pillars version, Kubernetes minor, distribution, node-count bucket); nothing else is collected.

[Build and API validation status](https://pillars-infra.github.io/network-gitops/#status) distinguishes build results, API contract testing, Artifact Hub indexing and scoped runtime evidence. A passing workflow is not a claim that every customer cluster is healthy.

The current candidate installs into an existing Kubernetes cluster. Its local installer UI handles private cluster credentials; GitHub Pages is a public discovery and configuration surface. SSH server provisioning and production multi-tenant installer authentication are not included. Fabric starts in observation mode and PublicEdge starts without business services.

## 中文

為你自己擁有的叢集打造的開源基礎設施。自帶叢集身分、設定與 artifact 儲存。每個產品都能獨立運行;RE8CH 等客戶使用的,與所有人取得的是同一套 release。

**[瀏覽 Pillars](https://pillars-infra.github.io/.github/) · [安裝 Pillars Network](https://pillars-infra.github.io/network-gitops/#start) · [已驗證候選版與安裝指令](https://github.com/pillars-infra/network-gitops/releases/tag/installer-v0.1.0-candidate.1)**

| 產品 | 負責範圍 | 原始碼與發佈 |
| --- | --- | --- |
| **Network GitOps** | 安裝、相依順序、身分保留、reconcile 與 server-side apply | [原始碼](https://github.com/pillars-infra/network-gitops) · [安裝器發佈](https://github.com/pillars-infra/network-gitops/releases) |
| **PublicEdge** · `edgectl` | 公開服務意圖、DNS 權威與其原生管理 API | [原始碼](https://github.com/pillars-infra/public-edge-manager) · [發佈](https://github.com/pillars-infra/public-edge-manager/releases) |
| **Advanced Fabric** · `fabricctl` | Fabric 觀測、設定與其原生管理 API | [原始碼](https://github.com/pillars-infra/advanced-fabrics-core) · [發佈](https://github.com/pillars-infra/advanced-fabrics-core/releases) |
| **AmongClusters** · `among` | 叢集註冊、私有聯邦與其原生管理 API | [原始碼](https://github.com/pillars-infra/among-clusters) · [發佈](https://github.com/pillars-infra/among-clusters/releases) |

每個元件各自維護 API、CLI、chart 與發佈產物。Network GitOps 只消費已釘選的結果,並負責安裝與 reconcile 層。客戶平台透過這個產品邊界請求交付,不會成為受管資源的另一個寫入者。

### 客戶

| 客戶 | 使用產品 | 部署狀態 | 使用情況 |
| --- | --- | --- | --- |
| **RE8CH** | Network GitOps、PublicEdge、Advanced Fabric、AmongClusters | [![RE8CH deployment](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch.json)](https://github.com/pillars-infra/network-gitops#customer-deployments--客戶部署) | [![RE8CH usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-usage.json)](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md) |
| **Atlantic** | Network GitOps、AmongClusters | [![Atlantic deployment](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic.json)](https://github.com/pillars-infra/network-gitops#customer-deployments--客戶部署) | [![Atlantic usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic-usage.json)](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md) |

Badge 由 [network-gitops](https://github.com/pillars-infra/network-gitops/blob/main/customers/customers.json) 中該客戶的交付 workflow 推導:`delivered`(全部通過)、`delivered · degraded`(所有 reconcile job 通過,但有 gate 失敗)、`failing`(交付失敗)或 `stale`(36 小時內無執行)。它代表交付執行結果,不代表網路可達性。使用情況 badge 來自客戶自願開啟的[聲明式回報](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md)(Pillars 版本、K8s minor、發行版、節點數區間),不收集其他資料。

[建置與 API 驗證狀態](https://pillars-infra.github.io/network-gitops/#status)分別呈現建置結果、API 契約測試、Artifact Hub 索引與限定範圍的執行期證據。Workflow 通過並不代表每個客戶叢集都健康。

目前的候選版安裝於既有的 Kubernetes 叢集。本機安裝器 UI 處理私密叢集憑證;GitHub Pages 只是公開的探索與設定介面。不包含 SSH 伺服器佈建與正式多租戶安裝器認證。Fabric 以觀測模式啟動,PublicEdge 啟動時不含業務服務。
