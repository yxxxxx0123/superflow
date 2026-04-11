# Superflow

> 将高级工程师方法论"安装"到任意项目，让 AI 编程助手自动遵循 **理解 → 聚焦 → 方案 → 评估 → 执行 → 验证** 的工作流。

Superflow 是一个 CLI 工具，为项目生成标准化的指令文件、Prompt、Agent 和经验库，配合 VS Code + GitHub Copilot Chat 使用，显著提升 AI 辅助编程的质量和一致性。

## 特性

- **一键初始化** — 自动生成 `.github/` 指令文件和 `.superflow/` 数据空间，零配置开箱即用
- **项目扫描** — 离线分析目录结构、技术栈、入口文件、构建命令，生成结构化扫描报告
- **经验积累** — 持久化记录踩坑 (pitfall)、有效模式 (pattern)、经验教训 (lesson)，防止重蹈覆辙
- **状态总览** — 一目了然查看项目理解文档、扫描报告、经验库统计和 Skill 文件状态
- **非侵入式** — 不修改项目原有文件，所有生成内容在 `.github/` 和 `.superflow/` 中

## 生成的文件结构

```
你的项目/
├── .github/
│   ├── copilot-instructions.md           # 全局工作流指令
│   ├── prompts/
│   │   ├── understand-project.prompt.md  # /understand-project 触发
│   │   ├── change-code.prompt.md         # /change-code 触发
│   │   └── record-lesson.prompt.md       # /record-lesson 触发
│   ├── skills/
│   │   └── explore/SKILL.md              # 探索模式技能
│   └── agents/
│       ├── explorer.agent.md             # 只读探索 Agent
│       └── reviewer.agent.md             # 影响评估 Agent
│
└── .superflow/
    ├── config.yaml                       # CLI 配置
    ├── scan-report.md                    # 项目扫描报告
    ├── project.md                        # AI 生成的项目理解文档
    └── memory/
        ├── lessons.md                    # 经验教训
        ├── pitfalls.md                   # 踩坑记录
        └── patterns.md                   # 有效模式
```

## 前置要求

- Python >= 3.9（命令行运行 `python --version` 查看）
- VS Code + [GitHub Copilot Chat](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat) 扩展

## 安装

**第一步：克隆 Superflow 仓库**

```bash
git clone https://github.com/yxxxxx0123/superflow.git
cd superflow
```

**第二步：安装到本地（以可编辑模式安装，方便后续更新）**

```bash
pip install -e .
```

安装完成后，`superflow` 命令即可在任意目录使用：

```bash
superflow --help
```

> 如果提示 `command not found`，说明 Python Scripts 目录不在 PATH 中。
> Windows 用户可以尝试 `python -m superflow --help`，或将 Python 安装目录下的 `Scripts/` 加入系统 PATH。

## 快速开始

### 第一步：初始化你的项目

进入你**自己的项目**目录（不是 Superflow 仓库），执行初始化：

```bash
cd path/to/your-project
superflow init
```

Superflow 会在你的项目中生成：
- `.github/copilot-instructions.md` — Copilot 全局工作流指令
- `.github/prompts/` — `/understand-project`、`/change-code`、`/record-lesson` 等 Prompt 文件
- `.github/agents/` — 只读探索 Agent 和影响评估 Agent
- `.superflow/` — 扫描报告、项目理解文档、经验库

> 如果你的项目已有 `.github/copilot-instructions.md`，init 会提示你选择**追加**（推荐）或跳过，不会破坏已有内容。

### 第二步：扫描项目结构

```bash
superflow scan
```

这一步会离线分析项目的目录结构、技术栈、入口文件、构建命令等，生成 `.superflow/scan-report.md`。

### 第三步：让 AI 理解你的项目

在 **VS Code Copilot Chat** 中输入：

```
/understand-project
```

Copilot 会读取扫描报告，深入分析关键文件，生成 `.superflow/project.md`（项目理解文档）。之后每次对话，Copilot 都会自动参考这份文档，无需重复解释项目背景。

### 第四步：使用标准化工作流开发

每次修改代码时，在 Copilot Chat 中输入：

```
/change-code
```

Copilot 会自动执行：**理解需求 → 查阅经验库 → 制定方案 → 评估影响 → 执行修改 → 验证结果**，避免直接"蒙头写代码"带来的隐患。

### 第五步：记录经验（对话结束前）

完成一次开发任务后，在 Copilot Chat 中输入：

```
/record-lesson
```

Copilot 会回顾本次对话，提取踩坑、有效模式、经验教训，写入 `.superflow/memory/` 下对应文件，下次开发时自动参考。

也可以直接用 CLI 快速记录：

```bash
superflow lesson -t pitfall "xxx 问题的原因和解决方法"
superflow lesson -t pattern "某个有效的实现模式"
```

## 命令参考

| 命令 | 说明 |
|------|------|
| `superflow init` | 初始化项目，生成指令文件和数据目录 |
| `superflow scan` | 扫描项目结构、技术栈、入口文件等 |
| `superflow lesson` | 记录经验（支持交互式和命令行模式） |
| `superflow status` | 查看工作流状态和经验库统计 |

### `superflow lesson` 示例

```bash
superflow lesson                         # 交互式输入
superflow lesson -t pitfall "PyQt5 截图不要保存文件，直接用 QBuffer"
superflow lesson -t pattern "复杂任务先拆分再逐步执行"
```

## 工作流概览

```
superflow init → superflow scan → /understand-project → /change-code → /record-lesson
     │                │                  │                    │               │
  生成指令文件     生成扫描报告      AI 生成项目理解     标准化代码修改    积累经验
```

## 依赖

- [Typer](https://typer.tiangolo.com/) — CLI 框架
- [Rich](https://rich.readthedocs.io/) — 终端美化输出
- [PyYAML](https://pyyaml.org/) — YAML 读写
- [pathspec](https://github.com/cpburnz/python-pathspec) — .gitignore 风格路径匹配

## 许可证

MIT
