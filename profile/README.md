<div align="center">

# Pillars Cloud · 創生雲

**[English](#english) · [中文](#中文)**

[![RE8CH native receipt](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-native.json)](https://github.com/pillars-infra/network-gitops#customer-deployments--客戶部署)
[![Contract validation](https://github.com/pillars-infra/network-gitops/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/pillars-infra/network-gitops/actions/workflows/validate.yml?query=branch%3Amain)

</div>

## English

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

| Customer | Products | Last successful native apply · 最近成功应用 | Usage |
| --- | --- | --- | --- |
| **RE8CH** | Network GitOps, PublicEdge, Advanced Fabric, AmongClusters | [![RE8CH native receipt](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-native.json)](https://github.com/pillars-infra/network-gitops#customer-deployments--客戶部署) | [![RE8CH usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-usage.json)](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md) |
| **Atlantic** | Network GitOps, AmongClusters, PublicEdge (authority DNS, native API, UDP transit) | [![Atlantic native receipt](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic-native.json)](https://github.com/pillars-infra/network-gitops#customer-deployments--客戶部署) | [![Atlantic usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic-usage.json)](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md) |

<details>
<summary>Migration history · 迁移历史</summary>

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

## 中文

為你自己擁有的叢集打造的開源基礎設施。自帶叢集身分、設定與 artifact 儲存。每個產品都能獨立運行;RE8CH 等客戶使用的,與所有人取得的是同一套 release。

**[瀏覽 Pillars](https://pillars-infra.github.io/.github/) · [安裝 Pillars Network](https://pillars-infra.github.io/network-gitops/#start) · [已驗證候選版與安裝指令](https://github.com/pillars-infra/network-gitops/releases/tag/installer-v0.1.0-candidate.6)**

| 產品 | 負責範圍 | 原始碼與發佈 |
| --- | --- | --- |
| **Network GitOps** | 安裝、相依順序、身分保留、reconcile 與 server-side apply | [原始碼](https://github.com/pillars-infra/network-gitops) · [安裝器發佈](https://github.com/pillars-infra/network-gitops/releases) |
| **PublicEdge** · `edgectl` | 公開服務意圖、DNS 權威與其原生管理 API | [原始碼](https://github.com/pillars-infra/public-edge-manager) · [發佈](https://github.com/pillars-infra/public-edge-manager/releases) |
| **Advanced Fabric** · `fabricctl` | Fabric 觀測、設定與其原生管理 API | [原始碼](https://github.com/pillars-infra/advanced-fabrics-core) · [發佈](https://github.com/pillars-infra/advanced-fabrics-core/releases) |
| **AmongClusters** · `among` | 叢集註冊、私有聯邦與其原生管理 API | [原始碼](https://github.com/pillars-infra/among-clusters) · [發佈](https://github.com/pillars-infra/among-clusters/releases) |

每個元件各自維護 API、CLI、chart 與發佈產物。Network GitOps 只消費已釘選的結果,並負責安裝與 reconcile 層。客戶平台透過這個產品邊界請求交付,不會成為受管資源的另一個寫入者。

### 客戶

| 客戶 | 使用產品 | Last successful native apply · 最近成功应用 | 使用情況 |
| --- | --- | --- | --- |
| **RE8CH** | Network GitOps、PublicEdge、Advanced Fabric、AmongClusters | [![RE8CH native receipt](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-native.json)](https://github.com/pillars-infra/network-gitops#customer-deployments--客戶部署) | [![RE8CH usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-usage.json)](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md) |
| **Atlantic** | Network GitOps、AmongClusters、PublicEdge（權威 DNS、原生 API、UDP 交換） | [![Atlantic native receipt](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic-native.json)](https://github.com/pillars-infra/network-gitops#customer-deployments--客戶部署) | [![Atlantic usage](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic-usage.json)](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md) |

<details>
<summary>Migration history · 迁移历史</summary>

| 客戶 | 舊交付 |
| --- | --- |
| **RE8CH** | [![re8ch legacy delivery](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fre8ch-delivery.json)](https://github.com/pillars-infra/network-gitops/actions/workflows/networking-reconcile.yml) |
| **Atlantic** | [![atlantic legacy delivery](https://img.shields.io/endpoint?url=https%3A%2F%2Fpillars-infra.github.io%2Fnetwork-gitops%2Fcustomer-status%2Fatlantic-delivery.json)](https://github.com/pillars-infra/network-gitops/actions/workflows/networking-reconcile.yml) |

</details>

此欄只記錄最近一次成功套用；不能據此推斷後續嘗試結果或目前工作負載的健康狀態。

原生 badge 來自正式 Rust 安裝器真正完成 reconcile 後寫入的聲明，版本由 release/source 編譯決定，保留原始成功觀察的小時。獨立的回報身分不能寫入叢集資源；重讀舊紀錄不會刷新成功時間。缺少回報、關閉回報與過期狀態保持明確。使用情況只公開自願啟用的[允許欄位](https://github.com/pillars-infra/network-gitops/blob/main/customers/USAGE.md)。舊 Actions 交付結果另列，不能當成原生安裝狀態。

[查看真實客戶回執](https://pillars-infra.github.io/network-gitops/#customers)。套用成功不代表所有工作負載就緒、每個元件已升級或消費流量通過。Atlantic 已獨立驗證 PublicEdge 權威 DNS、原生管理 API 與 UDP 交換，包含 CLI 設定及原生 reconcile 後的設定保留。此範圍不代表動態健康導向 DNS 選擇、共享網域授權或 Fabric 已實現。

[建置與 API 驗證狀態](https://pillars-infra.github.io/network-gitops/#status)分別呈現建置結果、API 契約測試、Artifact Hub 索引與限定範圍的執行期證據。Workflow 通過並不代表每個客戶叢集都健康。

目前的候選版安裝於既有的 Kubernetes 叢集。本機安裝器 UI 處理私密叢集憑證;GitHub Pages 只是公開的探索與設定介面。不包含 SSH 伺服器佈建與正式多租戶安裝器認證。Fabric 以觀測模式啟動,PublicEdge 啟動時不含業務服務。
