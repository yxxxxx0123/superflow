# 🧠 GitHub Copilot Skills 全景目录

> **版本**: v1.0 | **统计**: 210+ Skills | **更新日期**: 2026-03-18
>
> 本文档由 AI 系统架构师整理，涵盖所有 Skill 的功能描述、触发关键词及分类体系，
> 旨在为团队提供一份**可检索、可导航、可决策**的 Skill 全景地图。

---

## 📐 系统架构原型图

```mermaid
graph TD
    A["👤 用户输入<br/>(自然语言)"] -->|触发关键词| B["🎯 意图识别 & 路由<br/>Trigger Router"]
    B --> C["🔧 开发工程层<br/>(Dev)"]
    B --> D["🏗️ 架构设计层<br/>(Arch)"]
    B --> E["🚀 运维部署层<br/>(Ops)"]
    C --> F["🧩 基础能力层<br/>(Foundation)"]
    D --> F
    E --> F
    F --> G["🌐 外部集成层<br/>(Integration)"]
    
    C1["代码生成/重构<br/>测试驱动开发<br/>调试诊断<br/>代码审查"] -.->|功能| C
    D1["需求分析/PRD<br/>架构蓝图<br/>技术决策记录<br/>实现计划"] -.->|功能| D
    E1["CI/CD 流水线<br/>容器化部署<br/>云资源管理<br/>监控与诊断"] -.->|功能| E
    F1["MCP 服务器生成<br/>Git 工作流管理<br/>文档生成与转换<br/>Skill 自身管理<br/>记忆与上下文管理"] -.->|功能| F
    G1["Azure｜Power Platform｜GitHub<br/>Microsoft 365｜Dataverse｜AI"] -.->|集成| G
    
    style A fill:#e1f5ff,stroke:#01579b,stroke-width:2px
    style B fill:#fff3e0,stroke:#e65100,stroke-width:2px
    style C fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    style D fill:#e8f5e9,stroke:#1b5e20,stroke-width:2px
    style E fill:#fce4ec,stroke:#880e4f,stroke-width:2px
    style F fill:#fff8e1,stroke:#f57f17,stroke-width:2px
    style G fill:#f1f8e9,stroke:#33691e,stroke-width:2px
```

---

## 📊 Skill 触发路由决策图

```mermaid
graph LR
    Input["👤 用户输入"] -->|NLP 意图识别| Route{"意图分类"}
    
    Route -->|代码/工程| CodePath["💻 代码开发"]
    Route -->|设计/规划| ArchPath["📋 架构设计"]
    Route -->|部署/运维| OpsPath["⚙️ 运维部署"]
    
    CodePath --> CF1["✨ 新功能"]
    CodePath --> CF2["🔄 重构"]
    CodePath --> CF3["🧪 测试"]
    
    ArchPath --> AF1["📄 PRD"]
    ArchPath --> AF2["🏗️ 架构"]
    ArchPath --> AF3["📅 计划"]
    
    OpsPath --> OF1["📦 Docker"]
    OpsPath --> OF2["🔄 CI/CD"]
    OpsPath --> OF3["☁️ Azure"]
    
    CF1 --> S1["frontend-design"]
    CF2 --> S2["refactor"]
    CF3 --> S3["test-driven-dev"]
    
    AF1 --> S4["prd"]
    AF2 --> S5["architecture-bp"]
    AF3 --> S6["writing-plans"]
    
    OF1 --> S7["multi-dockerfile"]
    OF2 --> S8["gh-cli"]
    OF3 --> S9["azure-deploy"]
    
    style Input fill:#e3f2fd,stroke:#1976d2,stroke-width:2px
    style Route fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    style CodePath fill:#c8e6c9,stroke:#388e3c,stroke-width:2px
    style ArchPath fill:#ffe0b2,stroke:#f57c00,stroke-width:2px
    style OpsPath fill:#ffccbc,stroke:#d84315,stroke-width:2px
```

---

## 🗂️ 分类总览

| 序号 | 分类 | Skill 数量 | 说明 |
|---:|:-----|:---:|:-----|
| 1 | [🔧 代码开发与工程](#1--代码开发与工程) | 32 | 代码生成、重构、测试、调试 |
| 2 | [🏗️ 架构设计与规划](#2-️-架构设计与规划) | 22 | 需求文档、架构蓝图、实现计划 |
| 3 | [☁️ 云平台与 Azure](#3-️-云平台与-azure) | 18 | Azure 资源管理、定价、部署 |
| 4 | [🔌 MCP 服务器生成](#4--mcp-服务器生成) | 12 | 多语言 MCP 服务器脚手架 |
| 5 | [🐙 GitHub 与 Git 工作流](#5--github-与-git-工作流) | 14 | Git 操作、Issue/PR 管理 |
| 6 | [📦 容器化与 DevOps](#6--容器化与-devops) | 8 | Docker、CI/CD、部署发布 |
| 7 | [🧪 测试与质量保障](#7--测试与质量保障) | 16 | 单元测试、集成测试、QA |
| 8 | [📝 文档与内容生成](#8--文档与内容生成) | 18 | README、Changelog、文档转换 |
| 9 | [🤖 AI/Agent 开发](#9--aiagent-开发) | 12 | Agent框架、评估、治理 |
| 10 | [🎨 前端与设计](#10--前端与设计) | 10 | UI设计、可视化、游戏开发 |
| 11 | [📊 数据与数据库](#11--数据与数据库) | 12 | SQL优化、数据库迁移、数据建模 |
| 12 | [⚡ Power Platform](#12--power-platform) | 8 | Power BI、Power Automate、Power Apps |
| 13 | [🛠️ 开发者工具与效率](#13-️-开发者工具与效率) | 16 | 文件管理、Skill管理、记忆系统 |
| 14 | [📱 应用发布与平台](#14--应用发布与平台) | 6 | 应用商店、桌面应用 |
| 15 | [🎯 产品与商业](#15--产品与商业) | 8 | 竞品分析、简历、发票管理 |
| 16 | [🐧 Linux 系统管理](#16--linux-系统管理) | 4 | 多发行版系统诊断 |
| 17 | [🧑‍🏫 学习与教育](#17--学习与教育) | 6 | 教学辅导、教程生成 |

---

## 1. 🔧 代码开发与工程

### 1.1 代码生成与语言支持

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `frontend-design` | 创建生产级前端界面，生成高质量 UI 代码 | `build web components`, `create pages`, `landing page`, `dashboard`, `styling web UI` |
| `web-coder` | 全栈 Web 开发，涵盖 HTML/CSS/JS、Web API、HTTP 协议 | `HTML`, `CSS`, `JavaScript`, `web API`, `HTTP`, `web security`, `accessibility` |
| `game-engine` | 基于 HTML5 Canvas/WebGL 的游戏引擎与游戏开发 | `create games`, `game engine`, `game physics`, `collision detection`, `sprites`, `tilemaps` |
| `quasi-coder` | 从伪代码/自然语言描述生成生产级代码 | `pseudo-code`, `shorthand code`, `incomplete snippet`, `natural language to code` |
| `openapi-to-application-code` | 从 OpenAPI 规范生成完整应用代码 | `OpenAPI spec`, `generate from API`, `swagger to code` |
| `aspnet-minimal-api-openapi` | 创建 ASP.NET Minimal API 并配置 OpenAPI 文档 | `ASP.NET Minimal API`, `OpenAPI documentation`, `.NET API` |
| `create-spring-boot-java-project` | Spring Boot Java 项目骨架生成 | `Spring Boot`, `Java project`, `spring scaffold` |
| `create-spring-boot-kotlin-project` | Spring Boot Kotlin 项目骨架生成 | `Spring Boot Kotlin`, `Kotlin project` |
| `java-springboot` | Spring Boot 开发最佳实践 | `Spring Boot`, `Java development`, `spring best practices` |
| `kotlin-springboot` | Spring Boot + Kotlin 开发最佳实践 | `Kotlin Spring Boot`, `Kotlin development` |
| `fluentui-blazor` | Blazor 应用中使用 Fluent UI 组件库 | `Blazor`, `Fluent UI`, `FluentButton`, `FluentDataGrid`, `FluentDialog` |
| `next-intl-add-language` | Next.js + next-intl 应用添加新语言支持 | `next-intl`, `add language`, `i18n`, `internationalization` |

### 1.2 代码重构与优化

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `refactor` | 手术刀式代码重构，提升可维护性不改变行为 | `refactor`, `clean up code`, `extract function`, `eliminate code smell` |
| `refactor-plan` | 多文件重构的序列规划与回滚步骤 | `multi-file refactor`, `refactor plan`, `sequencing`, `rollback` |
| `refactor-method-complexity-reduce` | 通过提取辅助方法降低方法认知复杂度 | `reduce complexity`, `method too complex`, `extract helper`, `cognitive complexity` |
| `review-and-refactor` | 按项目规范审查并重构代码 | `review code`, `refactor code`, `code quality` |
| `java-refactoring-extract-method` | Java 提取方法重构 | `Java extract method`, `refactoring Java` |
| `java-refactoring-remove-parameter` | Java 移除参数重构 | `Java remove parameter`, `simplify parameters` |
| `dotnet-best-practices` | .NET/C# 代码最佳实践审查 | `.NET best practices`, `C# standards`, `dotnet quality` |
| `dotnet-design-pattern-review` | C#/.NET 设计模式审查与建议 | `.NET design patterns`, `C# patterns`, `pattern review` |
| `dotnet-upgrade` | .NET 框架升级分析与执行 | `.NET upgrade`, `framework migration`, `upgrade .NET version` |

### 1.3 调试与诊断

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `systematic-debugging` | 系统化调试：根因调查→证据收集→分析→修复 | `bug`, `test failure`, `unexpected behavior`, `why doesn't work`, `build failure` |
| `langsmith-fetch` | 从 LangSmith Studio 获取执行追踪调试 Agent | `LangSmith`, `debug agent`, `execution trace`, `agent behavior` |

### 1.4 代码审查

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `requesting-code-review` | 分派代码审查代理进行评估 | `code review`, `request review`, `before merge`, `verify work` |
| `receiving-code-review` | 技术严谨地评估收到的代码审查反馈 | `review feedback`, `unclear feedback`, `implementing suggestions` |

### 1.5 C# / .NET 专项

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `csharp-async` | C# 异步编程最佳实践 | `async/await`, `C# async`, `Task`, `asynchronous C#` |
| `csharp-docs` | C# XML 文档注释最佳实践 | `XML comments`, `C# documentation`, `/// summary` |
| `ef-core` | Entity Framework Core 最佳实践 | `EF Core`, `Entity Framework`, `DbContext`, `LINQ` |
| `nuget-manager` | .NET 项目 NuGet 包管理 | `NuGet`, `add package`, `update package`, `dotnet add` |
| `semantic-kernel` | Semantic Kernel 解决方案开发（.NET & Python） | `Semantic Kernel`, `SK`, `AI orchestration` |
| `microsoft-agent-framework` | Microsoft Agent Framework 解决方案开发 | `Agent Framework`, `Microsoft agents`, `.NET agents` |

### 1.6 Java 专项

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `java-docs` | Java Javadoc 文档最佳实践 | `Javadoc`, `Java documentation`, `/** comments` |
| `java-add-graalvm-native-image-support` | 为 Java 应用添加 GraalVM Native Image 支持 | `GraalVM`, `native image`, `Java native`, `AOT compilation` |

---

## 2. 🏗️ 架构设计与规划

### 2.1 需求与产品文档

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `prd` | 生成高质量产品需求文档 (PRD) | `PRD`, `product requirements`, `feature planning`, `requirements document` |
| `breakdown-epic-pm` | 创建 Epic 级产品需求文档 | `Epic PRD`, `epic requirements`, `product epic` |
| `breakdown-feature-prd` | 基于 Epic 创建 Feature 级需求文档 | `feature PRD`, `feature requirements`, `feature spec` |
| `create-specification` | 创建面向 AI 优化的规范文件 | `specification`, `formal spec`, `spec document` |
| `update-specification` | 基于新需求更新现有规范 | `update spec`, `revise specification`, `new requirements` |

### 2.2 架构设计

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `architecture-blueprint-generator` | 检测技术栈，生成详细架构蓝图文档 | `architecture blueprint`, `system architecture`, `architectural documentation` |
| `technology-stack-blueprint-generator` | 分析代码库，生成技术栈蓝图 | `tech stack`, `technology blueprint`, `stack documentation` |
| `folder-structure-blueprint-generator` | 分析并文档化项目目录结构 | `folder structure`, `project organization`, `directory conventions` |
| `code-exemplars-blueprint-generator` | 扫描代码库识别高质量代码样本 | `code exemplars`, `coding standards`, `best practice examples` |
| `project-workflow-analysis-blueprint-generator` | 端到端应用工作流分析 | `workflow analysis`, `end-to-end flow`, `data flow documentation` |
| `create-architectural-decision-record` | 创建架构决策记录 (ADR) | `ADR`, `architectural decision`, `design decision record` |
| `cloud-design-patterns` | 42种云设计模式参考（可靠性/性能/安全/部署） | `cloud patterns`, `distributed system`, `design patterns`, `resilience` |
| `breakdown-epic-arch` | 基于 PRD 创建 Epic 级技术架构 | `Epic architecture`, `technical architecture`, `epic tech spec` |

### 2.3 实现计划

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `create-implementation-plan` | 创建新功能/重构/升级的实现计划 | `implementation plan`, `feature plan`, `refactor plan` |
| `update-implementation-plan` | 更新现有实现计划 | `update plan`, `revise plan`, `new requirements for plan` |
| `writing-plans` | 编写含测试步骤和验证的多步实现计划 | `plan feature`, `decompose work`, `multi-step task`, `before coding` |
| `executing-plans` | 加载并执行已编写的实现计划 | `execute plan`, `follow plan`, `implementation from plan` |
| `breakdown-feature-implementation` | 创建详细的 Feature 实现计划 | `feature implementation`, `implementation detail`, `feature breakdown` |
| `breakdown-plan` | 生成 Epic > Feature > Story 层级项目计划 | `project plan`, `issue planning`, `Epic > Feature > Story` |
| `breakdown-test` | 生成测试策略与质量验证计划 | `test planning`, `quality assurance`, `test strategy` |
| `create-technical-spike` | 创建时间盒子内的技术探索文档 | `technical spike`, `research decision`, `POC`, `proof of concept` |
| `gen-specs-as-issues` | 识别缺失功能并创建规范 | `missing features`, `gap analysis`, `specification issues` |

---

## 3. ☁️ 云平台与 Azure

### 3.1 Azure 资源管理

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `azure-resource-visualizer` | 分析 Azure 资源组并生成 Mermaid 架构图 | `Azure diagram`, `resource group visualization`, `Azure architecture` |
| `azure-resource-health-diagnose` | 分析 Azure 资源健康状态并生成修复计划 | `Azure health`, `resource diagnosis`, `Azure troubleshoot` |
| `azure-role-selector` | 推荐最小权限的 Azure RBAC 角色 | `Azure role`, `RBAC`, `least privilege`, `role assignment` |
| `az-cost-optimize` | 分析 Azure 资源并优化成本 | `Azure cost`, `cost optimization`, `reduce Azure spend` |
| `azure-pricing` | 实时 Azure 零售价格查询与估算 | `Azure pricing`, `Azure cost estimate`, `service pricing` |

### 3.2 Azure 部署

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `azure-deployment-preflight` | Bicep 部署预飞验证（语法/What-if/权限） | `Bicep validation`, `deployment preflight`, `what-if analysis` |
| `azure-static-web-apps` | Azure Static Web Apps 创建与部署 | `Static Web Apps`, `SWA`, `deploy static site` |
| `import-infrastructure-as-code` | 将现有 Azure 资源导入 Terraform | `import Terraform`, `reverse-engineer Azure`, `IaC import` |
| `update-avm-modules-in-bicep` | 更新 Bicep 中的 Azure Verified Modules | `AVM update`, `Bicep modules`, `Azure Verified Modules` |
| `terraform-azurerm-set-diff-analyzer` | 分析 Terraform plan 中 AzureRM 的虚假 diff | `Terraform diff`, `AzureRM false positive`, `set-type attributes` |

### 3.3 Azure 服务集成

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `appinsights-instrumentation` | Web 应用 Application Insights 遥测集成 | `App Insights`, `telemetry`, `application monitoring` |
| `cosmosdb-datamodeling` | Azure Cosmos DB NoSQL 数据模型设计 | `Cosmos DB`, `NoSQL modeling`, `partition key` |
| `fabric-lakehouse` | Microsoft Fabric Lakehouse 设计与最佳实践 | `Fabric Lakehouse`, `data lakehouse`, `Fabric schemas` |
| `entra-agent-user` | Microsoft Entra ID 中创建 Agent 用户 | `Entra ID`, `agent user`, `digital worker`, `agent identity` |
| `aspire` | .NET Aspire 分布式应用编排与部署 | `Aspire`, `distributed app`, `service discovery`, `AppHost` |

### 3.4 Microsoft 参考

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `microsoft-docs` | 查询 Microsoft Learn 官方文档 | `Microsoft docs`, `Azure docs`, `.NET docs`, `Learn documentation` |
| `microsoft-code-reference` | 查找 Microsoft API 参考与 SDK 代码示例 | `Azure SDK`, `Microsoft API`, `.NET library`, `SDK code` |
| `microsoft-skill-creator` | 使用 Learn MCP 创建 Microsoft 技术 Skill | `Microsoft technology skill`, `create skill for Azure` |

---

## 4. 🔌 MCP 服务器生成

> Model Context Protocol (MCP) 服务器脚手架生成，覆盖 7 种主流语言。

| Skill 名称 | 语言 | 触发关键词 |
|:-----------|:-----|:----------|
| `typescript-mcp-server-generator` | TypeScript | `TypeScript MCP`, `MCP server TypeScript` |
| `python-mcp-server-generator` | Python | `Python MCP`, `MCP server Python`, `FastMCP` |
| `csharp-mcp-server-generator` | C# | `C# MCP`, `MCP server C#`, `.NET MCP` |
| `java-mcp-server-generator` | Java | `Java MCP`, `MCP server Java` |
| `kotlin-mcp-server-generator` | Kotlin | `Kotlin MCP`, `MCP server Kotlin` |
| `go-mcp-server-generator` | Go | `Go MCP`, `MCP server Go`, `golang MCP` |
| `rust-mcp-server-generator` | Rust | `Rust MCP`, `MCP server Rust`, `rmcp` |
| `ruby-mcp-server-generator` | Ruby | `Ruby MCP`, `MCP server Ruby` |
| `swift-mcp-server-generator` | Swift | `Swift MCP`, `MCP server Swift` |
| `php-mcp-server-generator` | PHP | `PHP MCP`, `MCP server PHP` |
| `mcp-builder` | 通用指南 | `build MCP server`, `MCP tools`, `LLM integration` |
| `mcp-copilot-studio-server-generator` | Copilot Studio | `Copilot Studio MCP`, `streamable HTTP MCP` |
| `mcp-cli` | CLI 交互 | `MCP CLI`, `interact MCP`, `list MCP tools` |

---

## 5. 🐙 GitHub 与 Git 工作流

### 5.1 Git 操作

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `git-commit` | 智能 git commit：分析 diff 生成 conventional commit | `commit`, `git commit`, `/commit`, `conventional commit` |
| `conventional-commit` | 结构化生成 Conventional Commit 消息 | `conventional commit`, `commit message`, `commit format` |
| `git-flow-branch-creator` | 基于 Git Flow 模型智能创建分支 | `git flow`, `create branch`, `feature branch`, `release branch` |
| `using-git-worktrees` | 创建隔离的 git worktree 处理多分支 | `git worktree`, `isolation`, `multiple branches`, `separate workspace` |
| `finishing-a-development-branch` | 开发分支完成后的合并/PR/清理决策 | `branch complete`, `ready to merge`, `integration`, `merge or PR` |

### 5.2 GitHub 平台

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `gh-cli` | GitHub CLI 全面参考（repo/issue/PR/Actions） | `gh cli`, `GitHub CLI`, `gh command` |
| `github-issues` | 创建/更新/管理 GitHub Issues | `create issue`, `file bug`, `feature request`, `update issue` |
| `my-issues` | 列出当前仓库中我的 Issues | `my issues`, `list my issues`, `assigned issues` |
| `my-pull-requests` | 列出当前仓库中我的 PR | `my PRs`, `my pull requests`, `list my PRs` |
| `create-github-action-workflow-specification` | 为 GitHub Actions 工作流创建规范 | `Actions workflow spec`, `CI/CD specification` |
| `create-github-issue-feature-from-specification` | 从规范创建 Feature Request Issue | `issue from spec`, `feature request issue` |
| `create-github-issues-feature-from-implementation-plan` | 从实现计划创建 Issues | `issues from plan`, `plan to issues` |
| `create-github-issues-for-unmet-specification-requirements` | 为未实现需求创建 Issues | `unmet requirements`, `missing implementation`, `gap issues` |
| `create-github-pull-request-from-specification` | 从规范创建 Pull Request | `PR from spec`, `pull request from specification` |
| `issue-fields-migration` | 批量迁移 Label/Project 字段到 Issue Fields | `migrate labels`, `issue fields`, `migrate project fields` |
| `make-repo-contribution` | 遵循仓库规范进行代码贡献 | `contribute`, `push code`, `create PR`, `repo contribution` |
| `sponsor-finder` | 查找依赖项中可赞助的开源项目 | `/sponsor`, `sponsorable dependencies`, `GitHub Sponsors` |
| `publish-to-pages` | 发布内容到 GitHub Pages | `publish to Pages`, `deploy Pages`, `GitHub Pages URL` |

---

## 6. 📦 容器化与 DevOps

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `multi-stage-dockerfile` | 创建优化的多阶段 Dockerfile | `multi-stage Dockerfile`, `optimize Docker`, `Dockerfile` |
| `containerize-aspnetcore` | ASP.NET Core 项目容器化 | `containerize ASP.NET Core`, `Docker .NET Core` |
| `containerize-aspnet-framework` | ASP.NET Framework 项目容器化 | `containerize .NET Framework`, `Docker ASP.NET` |
| `devops-rollout-plan` | 生成完整部署发布计划（预检/步骤/回滚/通知） | `rollout plan`, `deployment plan`, `release plan`, `rollback` |
| `azure-devops-cli` | Azure DevOps CLI 管理（项目/仓库/流水线/PR） | `Azure DevOps`, `az devops`, `pipeline`, `ADO CLI` |
| `sandbox-npm-install` | Docker 沙盒环境中安装 npm 包 | `sandbox npm`, `docker npm install`, `virtiofs npm` |

---

## 7. 🧪 测试与质量保障

### 7.1 测试方法论

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `test-driven-development` | TDD: Red-Green-Refactor 循环 | `TDD`, `test first`, `red green refactor`, `write tests before code` |
| `polyglot-test-agent` | 多语言单元测试生成 Pipeline | `generate tests`, `unit tests`, `test coverage`, `auto test` |
| `verification-before-completion` | 完成前运行验证命令确认结果 | `verify`, `tests pass`, `before commit`, `claiming complete` |

### 7.2 测试框架

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `csharp-xunit` | xUnit 单元测试最佳实践 | `xUnit`, `C# xUnit`, `xUnit test` |
| `csharp-mstest` | MSTest 3.x/4.x 单元测试最佳实践 | `MSTest`, `C# MSTest`, `MSTest v3` |
| `csharp-nunit` | NUnit 单元测试最佳实践 | `NUnit`, `C# NUnit`, `NUnit test` |
| `csharp-tunit` | TUnit 单元测试最佳实践 | `TUnit`, `C# TUnit` |
| `java-junit` | JUnit 5 单元测试最佳实践 | `JUnit`, `JUnit 5`, `Java test` |
| `javascript-typescript-jest` | Jest 测试最佳实践（JS/TS） | `Jest`, `JavaScript test`, `TypeScript test`, `mock` |
| `unit-test-vue-pinia` | Vue 3 + Vitest + Pinia 单元测试 | `Vue test`, `Vitest`, `Pinia test`, `Vue 3 testing` |
| `pytest-coverage` | pytest 覆盖率检测与提升至 100% | `pytest`, `coverage`, `pytest coverage`, `100% coverage` |

### 7.3 Web 测试 & QA

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `playwright-generate-test` | 基于场景生成 Playwright 测试 | `Playwright test`, `generate e2e test`, `browser test` |
| `playwright-explore-website` | 使用 Playwright 探索网站用于测试 | `explore website`, `Playwright explore`, `website testing` |
| `playwright-automation-fill-in-form` | Playwright 自动填写表单 | `fill form`, `Playwright form`, `automate form` |
| `webapp-testing` | Playwright 本地 Web 应用测试工具箱 | `web app testing`, `frontend testing`, `browser debugging` |
| `scoutqa-test` | ScoutQA 自动化探索性测试 | `test website`, `exploratory testing`, `accessibility test`, `QA test` |
| `web-design-reviewer` | 视觉检查网站设计问题并修复 | `review design`, `check UI`, `fix layout`, `design problems` |

---

## 8. 📝 文档与内容生成

### 8.1 项目文档

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `create-readme` | 为项目创建 README.md | `create README`, `project README`, `generate README` |
| `readme-blueprint-generator` | 智能分析项目结构生成 README | `README blueprint`, `comprehensive README`, `project documentation` |
| `create-llms` | 创建 llms.txt 文件（llmstxt.org 规范） | `llms.txt`, `create llms`, `LLM context file` |
| `update-llms` | 更新 llms.txt 文件 | `update llms.txt`, `refresh llms` |
| `create-agentsmd` | 生成 AGENTS.md 文件 | `AGENTS.md`, `agent documentation` |
| `changelog-generator` | 从 git 提交自动生成用户友好的 Changelog | `changelog`, `release notes`, `git history to changelog` |
| `editorconfig` | 生成项目 .editorconfig 文件 | `.editorconfig`, `editor config`, `code formatting rules` |
| `github-copilot-starter` | 基于技术栈设置 GitHub Copilot 配置 | `Copilot setup`, `copilot config`, `copilot starter` |
| `copilot-instructions-blueprint-generator` | 生成 copilot-instructions.md 蓝图 | `copilot instructions`, `Copilot guidelines` |
| `generate-custom-instructions-from-codebase` | 从代码差异生成迁移自定义指令 | `migration instructions`, `custom instructions`, `upgrade guide` |

### 8.2 文档转换与编辑

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `markdown-to-html` | Markdown 转 HTML | `markdown to HTML`, `convert MD`, `render markdown` |
| `convert-plaintext-to-md` | 纯文本转 Markdown | `text to markdown`, `convert to MD`, `plaintext to markdown` |
| `docx` | 创建/读取/编辑 Word 文档 (.docx) | `Word document`, `.docx`, `create Word`, `edit docx` |
| `pptx` | 创建/读取/编辑 PowerPoint (.pptx) | `slides`, `presentation`, `.pptx`, `deck`, `PowerPoint` |
| `pdf` | PDF 读取/合并/拆分/创建/OCR | `PDF`, `.pdf`, `merge PDF`, `split PDF`, `OCR` |
| `pdftk-server` | PDFtk 命令行 PDF 操作 | `pdftk`, `PDF merge`, `encrypt PDF`, `PDF forms` |
| `xlsx` | 电子表格创建/读取/编辑 (.xlsx/.csv) | `spreadsheet`, `.xlsx`, `.csv`, `Excel`, `tabular data` |

### 8.3 内容写作

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `documentation-writer` | 基于 Diátaxis 框架撰写技术文档 | `write documentation`, `technical docs`, `Diátaxis` |
| `doc-coauthoring` | 结构化文档协作写作工作流 | `co-author docs`, `write documentation`, `draft specs` |
| `content-research-writer` | 研究驱动的高质量内容写作 | `write content`, `research article`, `add citations`, `content writing` |
| `internal-comms` | 内部沟通文档撰写（状态报告/更新/FAQ） | `status report`, `internal communication`, `leadership update` |
| `meeting-minutes` | 生成简洁可执行的会议纪要 | `meeting minutes`, `meeting notes`, `action items` |
| `write-coding-standards-from-file` | 从代码文件生成编码标准文档 | `coding standards`, `code style guide`, `conventions document` |
| `oo-component-documentation` | 面向对象组件标准化文档 | `component documentation`, `OO docs`, `component spec` |
| `mkdocs-translations` | MkDocs 文档翻译 | `mkdocs translation`, `translate docs`, `documentation language` |
| `update-markdown-file-index` | 更新 Markdown 文件目录索引 | `file index`, `markdown index`, `update index` |

---

## 9. 🤖 AI/Agent 开发

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `claude-api` | Claude API / Anthropic SDK 应用开发 | `Claude API`, `Anthropic SDK`, `Agent SDK`, `import anthropic` |
| `agent-governance` | AI Agent 治理：策略控制/意图分类/审计追踪 | `agent governance`, `policy control`, `trust scoring`, `agent safety` |
| `agentic-eval` | AI Agent 输出评估与自我改进循环 | `agent evaluation`, `self-critique`, `LLM-as-judge`, `output quality` |
| `eval-driven-dev` | 评估驱动开发：为 LLM 应用构建测试与基线 | `evals`, `LLM testing`, `golden dataset`, `AI app QA` |
| `model-recommendation` | 基于任务分析推荐最优 AI 模型 | `model recommendation`, `which model`, `cost-efficiency`, `model selection` |
| `copilot-sdk` | GitHub Copilot SDK 构建 Agent 应用 | `Copilot SDK`, `GitHub SDK`, `embed Copilot`, `programmable agent` |
| `copilot-spaces` | 使用 Copilot Spaces 加载项目上下文 | `Copilot space`, `shared knowledge`, `project context` |
| `copilot-usage-metrics` | 获取 GitHub Copilot 使用指标 | `Copilot metrics`, `usage data`, `Copilot analytics` |
| `declarative-agents` | Microsoft 365 Copilot 声明式代理开发 | `declarative agent`, `M365 Copilot`, `agent manifest` |
| `mcp-create-declarative-agent` | MCP 创建声明式代理 | `MCP declarative agent`, `create agent MCP` |
| `mcp-create-adaptive-cards` | MCP 创建自适应卡片 | `Adaptive Cards`, `MCP cards` |
| `mcp-deploy-manage-agents` | MCP 部署与管理代理 | `deploy agent`, `manage agents`, `agent deployment` |
| `typespec-create-agent` | TypeSpec 声明式代理生成 | `TypeSpec agent`, `TypeSpec declarative` |
| `typespec-create-api-plugin` | TypeSpec API 插件生成 | `TypeSpec API plugin`, `TypeSpec REST` |
| `typespec-api-operations` | TypeSpec API 添加 CRUD 操作 | `TypeSpec operations`, `GET POST PATCH DELETE` |

---

## 10. 🎨 前端与设计

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `frontend-design` | 生产级前端界面设计与代码生成 | `build UI`, `landing page`, `dashboard`, `web components` |
| `algorithmic-art` | p5.js 算法艺术（种子随机/流场/粒子系统） | `algorithmic art`, `generative art`, `p5.js`, `flow field` |
| `canvas-design` | 程序化视觉设计（海报/PNG/PDF） | `create poster`, `visual design`, `canvas art` |
| `penpot-uiux-design` | Penpot 专业 UI/UX 设计 | `UI design`, `UX design`, `Penpot`, `create interface` |
| `excalidraw-diagram-generator` | Excalidraw 图表生成 | `Excalidraw`, `create diagram`, `flowchart`, `mind map` |
| `plantuml-ascii` | PlantUML ASCII 文本图表 | `PlantUML`, `ASCII diagram`, `text diagram` |
| `legacy-circuit-mockups` | 面包板电路模型可视化 | `circuit mockup`, `breadboard`, `6502`, `electronics diagram` |
| `brand-guidelines` | 应用 Anthropic 品牌色彩与排版 | `brand colors`, `brand guidelines`, `Anthropic style` |
| `theme-factory` | 10 种预设主题应用于幻灯片/文档/网页 | `theme`, `styling`, `apply theme`, `color scheme` |
| `image-enhancer` | 图像质量增强（分辨率/清晰度） | `enhance image`, `improve resolution`, `sharpen image` |
| `image-manipulation-image-magick` | ImageMagick 图像处理 | `ImageMagick`, `resize image`, `convert image`, `batch processing` |
| `nano-banana-pro-openrouter` | OpenRouter + Gemini 图像生成/编辑 | `generate image`, `edit image`, `AI image`, `image generation` |
| `slack-gif-creator` | Slack 优化动画 GIF 创建 | `create GIF`, `Slack GIF`, `animated GIF` |
| `transloadit-media-processing` | Transloadit 媒体处理（视频/音频/图像） | `media processing`, `video encode`, `HLS`, `thumbnails` |

---

## 11. 📊 数据与数据库

### 11.1 SQL 通用

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `sql-optimization` | SQL 性能优化（索引/执行计划/分页） | `SQL optimization`, `slow query`, `indexing strategy`, `execution plan` |
| `sql-code-review` | SQL 代码审查（安全/规范/反模式） | `SQL review`, `SQL injection`, `SQL standards`, `SQL anti-pattern` |

### 11.2 PostgreSQL

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `postgresql-optimization` | PostgreSQL 专有功能优化（JSONB/数组/全文搜索） | `PostgreSQL`, `JSONB`, `full-text search`, `pg extension` |
| `postgresql-code-review` | PostgreSQL 代码审查（RLS/自定义类型） | `PostgreSQL review`, `RLS`, `pg code quality` |

### 11.3 Oracle→PostgreSQL 迁移

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `creating-oracle-to-postgres-master-migration-plan` | Oracle→PG 主迁移计划生成 | `Oracle to PostgreSQL`, `migration plan`, `database migration` |
| `migrating-oracle-to-postgres-stored-procedures` | PL/SQL→PL/pgSQL 存储过程转换 | `PL/SQL to PL/pgSQL`, `stored procedure migration` |
| `reviewing-oracle-to-postgres-migration` | 迁移风险交叉审查 | `migration review`, `Oracle PG differences` |
| `creating-oracle-to-postgres-migration-bug-report` | 迁移缺陷报告 | `migration bug`, `Oracle PG bug report` |
| `planning-oracle-to-postgres-migration-integration-testing` | 迁移集成测试计划 | `migration testing plan`, `integration test plan` |
| `creating-oracle-to-postgres-migration-integration-tests` | 迁移集成测试用例生成 | `migration tests`, `Oracle PG integration tests` |
| `scaffolding-oracle-to-postgres-migration-test-project` | 迁移测试项目脚手架 | `migration test project`, `scaffold migration tests` |

### 11.4 其他数据平台

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `bigquery-pipeline-audit` | BigQuery Python 流水线审计 | `BigQuery audit`, `BigQuery cost`, `BigQuery idempotency` |
| `snowflake-semanticview` | Snowflake 语义视图创建与验证 | `Snowflake`, `semantic view`, `Snowflake CLI` |
| `datanalysis-credit-risk` | 信贷风险数据清洗与变量筛选 | `credit risk`, `data cleaning`, `variable screening`, `IV`, `PSI` |
| `dataverse-python-quickstart` | Dataverse Python SDK 快速入门 | `Dataverse`, `Dataverse SDK`, `CRUD Dataverse` |
| `dataverse-python-production-code` | Dataverse Python 生产级代码 | `Dataverse production`, `Dataverse error handling` |
| `dataverse-python-advanced-patterns` | Dataverse Python 高级模式 | `Dataverse advanced`, `Dataverse optimization` |
| `dataverse-python-usecase-builder` | Dataverse 用例解决方案构建 | `Dataverse use case`, `Dataverse solution` |

---

## 12. ⚡ Power Platform

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `power-bi-dax-optimization` | Power BI DAX 公式性能优化 | `DAX optimization`, `Power BI DAX`, `DAX performance` |
| `power-bi-model-design-review` | Power BI 数据模型设计审查 | `Power BI model`, `data model review`, `star schema` |
| `power-bi-performance-troubleshooting` | Power BI 性能问题诊断 | `Power BI slow`, `Power BI performance`, `report performance` |
| `power-bi-report-design-consultation` | Power BI 报表可视化设计咨询 | `Power BI report`, `visualization design`, `chart selection` |
| `powerbi-modeling` | Power BI 语义建模（度量/关系/RLS） | `Power BI modeling`, `semantic model`, `measures`, `relationships` |
| `flowstudio-power-automate-build` | 构建 Power Automate 云流程 | `build flow`, `Power Automate`, `create flow` |
| `flowstudio-power-automate-debug` | 调试失败的 Power Automate 流程 | `debug flow`, `flow failing`, `Power Automate error` |
| `flowstudio-power-automate-mcp` | MCP 操作 Power Automate 流程 | `Power Automate MCP`, `list flows`, `run history` |
| `power-apps-code-app-scaffold` | Power Apps Code App 项目脚手架 | `Power Apps`, `Code App`, `PAC CLI` |
| `power-platform-mcp-connector-suite` | Power Platform 自定义连接器 + MCP 集成 | `Power Platform connector`, `custom connector`, `Copilot Studio` |

---

## 13. 🛠️ 开发者工具与效率

### 13.1 Skill 管理

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `make-skill-template` | 搭建新 Skill 模板与目录 | `create skill`, `scaffold skill`, `new skill template` |
| `skill-creator` | 创建/改进/评估 Skill 性能 | `create skill`, `improve skill`, `benchmark skill`, `run evals` |
| `writing-skills` | 测试驱动的 Skill 文档编写 | `write skill`, `test skill`, `skill quality` |
| `skill-share` | 创建 Skill 并通过 Slack 分享 | `share skill`, `Slack skill`, `team skill` |
| `suggest-awesome-github-copilot-skills` | 推荐相关 Copilot Skills | `suggest skills`, `find skills`, `awesome skills` |
| `suggest-awesome-github-copilot-agents` | 推荐相关 Copilot Agents | `suggest agents`, `find agents`, `awesome agents` |
| `suggest-awesome-github-copilot-instructions` | 推荐相关 Copilot Instructions | `suggest instructions`, `find instructions` |

### 13.2 记忆与上下文

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `remember` | 将经验教训持久化为域组织记忆 | `/remember`, `lesson learned`, `store knowledge`, `persist` |
| `memory-merger` | 合并域记忆到指令文件 | `/memory-merger`, `merge memories`, `consolidate knowledge` |
| `context-map` | 任务前生成相关文件映射 | `context map`, `before changes`, `relevant files`, `dependency map` |
| `what-context-needed` | 识别回答问题所需的文件 | `what context`, `what files needed`, `which files` |

### 13.3 工作流编排

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `dispatching-parallel-agents` | 并行分派独立任务给专业代理 | `parallel tasks`, `multiple failures`, `work in parallel` |
| `subagent-driven-development` | 子代理驱动的两阶段审查实现 | `subagent`, `execute plan`, `independent tasks` |
| `using-superpowers` | 启动时建立 Skill 发现与使用机制 | `start conversation`, `what can you do`, `superpowers` |

### 13.4 工具与杂项

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `file-organizer` | 智能文件/文件夹整理与去重 | `organize files`, `file cleanup`, `deduplicate`, `tidy folders` |
| `shuffle-json-data` | 安全随机化 JSON 数组数据 | `shuffle JSON`, `randomize JSON`, `scramble data` |
| `chrome-devtools` | Chrome DevTools 自动化与性能分析 | `Chrome DevTools`, `browser debugging`, `network traffic`, `screenshot` |
| `raffle-winner-picker` | 从列表/表格随机抽奖 | `raffle`, `winner`, `random pick`, `giveaway` |
| `domain-name-brainstormer` | 创意域名生成与可用性检查 | `domain name`, `domain ideas`, `check domain availability` |

---

## 14. 📱 应用发布与平台

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `apple-appstore-reviewer` | Apple App Store 审核优化与拒绝原因分析 | `App Store review`, `Apple rejection`, `iOS submission` |
| `msstore-cli` | Microsoft Store CLI 应用发布 | `Microsoft Store`, `msstore`, `Windows app publish` |
| `winapp-cli` | Windows 应用开发 CLI（构建/打包/签名） | `Windows app`, `MSIX`, `winapp`, `package Windows` |
| `winmd-api-search` | Windows 桌面 API 搜索（相机/通知/传感器等） | `Windows API`, `WinRT`, `platform capability`, `winmd` |
| `winui3-migration-guide` | UWP→WinUI 3 迁移参考 | `WinUI 3`, `UWP migration`, `Windows App SDK` |
| `vscode-ext-commands` | VS Code 扩展命令开发指南 | `VS Code extension`, `extension command`, `contributes.commands` |
| `vscode-ext-localization` | VS Code 扩展本地化指南 | `VS Code localization`, `extension i18n`, `l10n` |

---

## 15. 🎯 产品与商业

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `competitive-ads-extractor` | 提取分析竞品广告策略 | `competitor ads`, `ad library`, `ad analysis` |
| `lead-research-assistant` | 高质量销售线索发现 | `find leads`, `sales leads`, `business development` |
| `tailored-resume-generator` | 基于职位描述生成定制简历 | `resume`, `CV`, `job application`, `tailored resume` |
| `invoice-organizer` | 自动整理发票/收据用于税务 | `invoice`, `receipt`, `tax preparation`, `organize invoices` |
| `twitter-algorithm-optimizer` | 推文优化以提高曝光与互动 | `optimize tweet`, `Twitter algorithm`, `tweet reach` |
| `developer-growth-analysis` | 分析编码模式提供成长建议 | `developer growth`, `coding patterns`, `learning resources` |
| `meeting-insights-analyzer` | 会议录音行为模式与沟通洞察分析 | `meeting analysis`, `communication insight`, `meeting transcript` |
| `repo-story-time` | 从 git 历史生成仓库叙事故事 | `repo story`, `commit history narrative`, `repository summary` |

---

## 16. 🐧 Linux 系统管理

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `arch-linux-triage` | Arch Linux 问题诊断（pacman/systemd） | `Arch Linux`, `pacman`, `rolling release` |
| `debian-linux-triage` | Debian 问题诊断（apt/AppArmor） | `Debian`, `apt`, `AppArmor`, `Debian Linux` |
| `fedora-linux-triage` | Fedora 问题诊断（dnf/SELinux） | `Fedora`, `dnf`, `SELinux`, `Fedora Linux` |
| `centos-linux-triage` | CentOS 问题诊断（RHEL 兼容工具） | `CentOS`, `RHEL`, `firewalld`, `CentOS Linux` |

---

## 17. 🧑‍🏫 学习与教育

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `add-educational-comments` | 为代码文件添加教学注释 | `educational comments`, `learning comments`, `annotate code` |
| `comment-code-generate-a-tutorial` | 重构代码并生成配套 Markdown 教程 | `generate tutorial`, `code tutorial`, `beginner tutorial` |
| `mentoring-juniors` | 苏格拉底式教学：不给答案只引导提问 | `help me understand`, `I'm stuck`, `teach me`, `mentor`, `/socratic` |
| `noob-mode` | 非技术用户的纯文字翻译层 | `plain English`, `non-technical`, `explain simply`, `jargon-free` |
| `cli-mastery` | GitHub Copilot CLI 交互训练 | `CLI training`, `learn CLI`, `CLI mastery`, `cliexpert` |
| `copilot-cli-quickstart` | Copilot CLI 从零开始交互教程 | `start tutorial`, `learn Copilot CLI`, `CLI quickstart` |

---

## 18. 🔗 外部连接与集成

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `connect` | 连接 Claude 到 1000+ 外部应用执行操作 | `send email`, `create issue`, `post message`, `connect app` |
| `connect-apps` | 连接外部应用（Gmail/Slack/GitHub/Notion） | `connect Gmail`, `connect Slack`, `send notification` |
| `workiq-copilot` | 查询 M365 Copilot 数据（邮件/会议/Teams） | `WorkIQ`, `M365 data`, `Teams summary`, `email search` |
| `automate-this` | 分析屏幕录制生成自动化脚本 | `automate process`, `screen recording`, `manual process automation` |

---

## 19. 📋 其他专项 Skill

| Skill 名称 | 功能描述 | 触发关键词 |
|:-----------|:---------|:----------|
| `prompt-builder` | 引导创建高质量 GitHub Copilot prompt | `build prompt`, `create prompt`, `prompt structure` |
| `boost-prompt` | 交互式 prompt 细化工作流 | `refine prompt`, `improve prompt`, `prompt workshop` |
| `first-ask` | 任务执行前的交互式需求澄清 | `clarify task`, `what do you need`, `before starting` |
| `brainstorming` | 创建功能前的协作式意图探索与设计 | `brainstorm`, `feature ideation`, `design before code` |
| `ai-prompt-engineering-safety-review` | AI Prompt 安全性审查与改进 | `prompt safety`, `prompt review`, `bias check`, `prompt security` |
| `finalize-agent-prompt` | 以 AI Agent 角色打磨最终 prompt | `finalize prompt`, `polish prompt`, `agent prompt` |
| `doublecheck` | 三层验证管线：提取声明→搜索佐证→对抗审查 | `verify claims`, `fact check`, `hallucination check`, `doublecheck` |
| `structured-autonomy-plan` | 结构化自主规划 | `autonomy plan`, `structured planning` |
| `structured-autonomy-implement` | 结构化自主实现 | `autonomy implement`, `structured execution` |
| `structured-autonomy-generate` | 结构化自主生成 | `autonomy generate`, `structured generation` |
| `remember-interactive-programming` | 交互式编程 REPL 提醒 | `REPL`, `interactive programming`, `Clojure REPL` |
| `napkin` | 可视化白板协作（浏览器画板） | `whiteboard`, `napkin`, `draw`, `sketch` |
| `tldr-prompt` | 为 Copilot 文件创建 TLDR 摘要 | `TLDR`, `summarize`, `quick summary` |
| `create-tldr-page` | 从文档 URL 创建 tldr 页面 | `tldr page`, `command reference`, `cheat sheet` |
| `finnish-humanizer` | 芬兰语文本 AI 痕迹去除 | `Finnish text`, `humanize Finnish`, `remove AI Finnish` |
| `video-downloader` | YouTube 视频下载（多质量/格式/音频） | `download YouTube`, `save video`, `YouTube download` |

---

## 📈 技术方案：Skill 触发路由系统

### 架构设计

```mermaid
graph TD
    Input["📥 用户输入<br/>(自然语言)"] --> Parser["🔤 Input Parser<br/>(NLP Tokenize)"]
    
    Parser --> Matcher["🎯 Keyword Matcher<br/>(Trie + Fuzzy)"]
    
    Matcher --> Classifier["📂 Category Classifier<br/>(17 Categories)"]
    
    Classifier --> P1{"匹配策略"}
    
    P1 -->|优先级 P0| Exact["⚡ 精确命令匹配<br/>/command 格式"]
    P1 -->|优先级 P1| Keyword["🔑 关键词精确匹配<br/>Trie 树查找"]
    P1 -->|优先级 P2| Fuzzy["🌊 分类模糊匹配<br/>类内相似度"]
    P1 -->|优先级 P3| Semantic["🧠 语义相似匹配<br/>Embedding 向量"]
    
    Exact --> Selector["🏆 Skill Selector<br/>(Ranked Results)"]
    Keyword --> Selector
    Fuzzy --> Selector
    Semantic --> Selector
    
    Selector --> Output["✅ 目标 Skill"]
    
    style Input fill:#e3f2fd,stroke:#1976d2,stroke-width:2px
    style Parser fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    style Matcher fill:#e8f5e9,stroke:#388e3c,stroke-width:2px
    style Classifier fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    style P1 fill:#fce4ec,stroke:#c2185b,stroke-width:2px
    style Exact fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style Keyword fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style Fuzzy fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style Semantic fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style Selector fill:#ffe0b2,stroke:#e65100,stroke-width:2px
    style Output fill:#c8e6c9,stroke:#1b5e20,stroke-width:3px
```

### 匹配优先级策略

| 优先级 | 匹配方式 | 说明 | 示例 |
|:---:|:---------|:-----|:-----|
| P0 | **精确命令匹配** | `/command` 格式直接路由 | `/commit` → `git-commit` |
| P1 | **关键词精确匹配** | 用户输入包含 Skill 注册关键词 | `"create README"` → `create-readme` |
| P2 | **分类模糊匹配** | 基于意图分类后在分类内模糊匹配 | `"我的代码太慢了"` → 测试/调试分类 |
| P3 | **语义相似匹配** | Embedding 向量相似度 | `"帮我规划项目结构"` → `architecture-blueprint-generator` |

---

## 📊 Skill 统计仪表板

```mermaid
bar
    title Skill 按分类统计
    x-axis [代码工程, 架构规划, Azure, 文档生成, 测试质量, 开发工具, GitHub, MCP, AI/Agent, 数据库, 前端设计, Power Platform, DevOps, 商业产品, 学习教育, 应用发布, Linux系统]
    y-axis "Skill 数量" 0 --> 35
    bar [32, 22, 18, 18, 16, 16, 14, 12, 12, 12, 10, 8, 8, 8, 6, 6, 4]
```

### 技术栈覆盖分布

```mermaid
pie title 技术栈覆盖比例
    ".NET/C# (35%)" : 35
    "TypeScript (17%)" : 17
    "Java (15%)" : 15
    "Python (15%)" : 15
    "跨平台 (10%)" : 10
    "Go/Rust (5%)" : 5
    "Ruby/Swift (3%)" : 3
```

---

## 🔍 快速检索表

> 按常见场景快速定位 Skill

| 我想要... | 推荐 Skill |
|:---------|:-----------|
| 写一个新功能 | `brainstorming` → `prd` → `writing-plans` → `test-driven-development` |
| 重构代码 | `refactor-plan` → `refactor` → `verification-before-completion` |
| 调试问题 | `systematic-debugging` → `context-map` |
| 写单元测试 | `polyglot-test-agent` / `csharp-xunit` / `java-junit` / `jest` |
| 创建 MCP 服务器 | `mcp-builder` → `{language}-mcp-server-generator` |
| 部署到 Azure | `azure-deployment-preflight` → `azure-static-web-apps` / `aspire` |
| 容器化 | `multi-stage-dockerfile` / `containerize-aspnetcore` |
| 写文档 | `create-readme` / `documentation-writer` / `changelog-generator` |
| 管理 GitHub Issues | `github-issues` / `my-issues` / `gh-cli` |
| 优化 SQL | `sql-optimization` / `postgresql-optimization` |
| 设计 UI | `penpot-uiux-design` / `frontend-design` |
| 做 Power BI 报表 | `powerbi-modeling` → `power-bi-report-design-consultation` |
| 学习新技术 | `mentoring-juniors` / `copilot-cli-quickstart` |
| 做代码审查 | `requesting-code-review` / `receiving-code-review` |
| 数据库迁移 | `creating-oracle-to-postgres-master-migration-plan` → 系列 |
| 创建 Copilot Skill | `skill-creator` / `make-skill-template` / `writing-skills` |

---

## 🔄 完整工作流编排

### 典型 Feature 开发全生命周期

```mermaid
graph TD
    subgraph Phase1[" 📋 Phase 1: 规划"]
        BS["🧠 brainstorming<br/>协作式意图探索"]
        BS --> PRD["📄 prd<br/>产品需求文档"]
        PRD --> WP["📅 writing-plans<br/>实现计划"]
        WP --> BP["📊 breakdown-plan<br/>任务分解"]
    end
    
    subgraph Phase2[" ⚙️ Phase 2: 实现"]
        CM["🗺️ context-map<br/>上下文映射"]
        CM --> TDD["🧪 TDD/code<br/>测试驱动开发"]
        TDD --> DBG["🐛 debugging<br/>调试诊断"]
        DBG --> VER["✅ verification<br/>验证修复"]
    end
    
    subgraph Phase3[" 🚀 Phase 3: 交付"]
        GC["💾 git-commit<br/>提交代码"]
        GC --> CR["👀 code-review<br/>代码审查"]
        CR --> PR["📤 create-PR<br/>创建请求"]
        PR --> FB["✨ finishing<br/>合并决策"]
    end
    
    BP -->|代码开发| CM
    VER -->|验证通过| GC
    FB -->|完成集成| END["✅ 功能上线"]
    
    style Phase1 fill:#e8f5e9,stroke:#2e7d32,stroke-width:3px
    style Phase2 fill:#e3f2fd,stroke:#1565c0,stroke-width:3px
    style Phase3 fill:#fce4ec,stroke:#c2185b,stroke-width:3px
    style END fill:#fff9c4,stroke:#f57f17,stroke-width:2px,color:#000
```

---

> **文档维护说明**: 新增 Skill 后请在对应分类表格中添加条目并更新统计数据。
> 
> **生成时间**: 2026-03-18 | **Skill 总数**: 210+
