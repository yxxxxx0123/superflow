# Superflow

> 将高级工程师方法论"安装"到任意项目，让 AI 编程助手自动遵循 **理解 → 聚焦 → 方案 → 评估 → 执行 → 验证** 的工作流。

Superflow 是一个 CLI 工具，为项目生成标准化的指令文件、Prompt、Agent 和经验库，配合 VS Code + GitHub Copilot Chat 使用，显著提升 AI 辅助编程的质量和一致性。

## 特性

- **一键初始化** — 自动生成 `.github/` 指令文件和 `.superflow/` 数据空间，零配置开箱即用
- **项目扫描** — 离线分析目录结构、技术栈、入口文件、构建命令，生成结构化扫描报告
- **经验积累** — 持久化记录踩坑 (pitfall)、有效模式 (pattern)、经验教训 (lesson)，防止重蹈覆辙
- **状态总览** — 一目了然查看项目理解文档、扫描报告、经验库统计和 Skill 文件状态
- **非侵入式** — 不修改项目原有文件，所有生成内容在 `.github/` 和 `.superflow/` 中

## 前置要求

- Python >= 3.9
- VS Code + [GitHub Copilot Chat](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat) 扩展（需要 **Agent 模式**支持）

## 安装

推荐使用 [pipx](https://pipx.pypa.io/)，安装后自动配置 PATH：

```bash
pip install pipx
pipx ensurepath
pipx install superflow
```

安装后重新打开终端，运行 `superflow --help` 验证安装成功。

**或直接用 pip：**

```bash
pip install superflow
```

> 如果 `superflow` 命令找不到，运行 `pipx ensurepath` 或将 Python Scripts 目录加入 PATH，然后重新打开终端。

## 快速开始

### 第一步：初始化项目

进入你的项目目录，运行：

```bash
cd your-project
superflow init
```

`init` 会在项目中生成 `.github/` 指令文件和 `.superflow/` 数据目录。

如果 `.github/copilot-instructions.md` 已存在，会提示你选择追加还是跳过：

```
⚠ .github/copilot-instructions.md 已存在
  选择操作: [a]追加 / [s]跳过 (s):
```

**已有旧版本 superflow？** 用以下命令更新 prompt 文件而不重新初始化：

```bash
superflow init --update-prompts
```

### 第二步：扫描项目

```bash
superflow scan
```

扫描当前目录，分析技术栈、目录结构、入口文件，生成 `.superflow/scan-report.md`。扫描时自动读取 `.gitignore` 排除无关文件。

### 第三步：在 Copilot Chat 中使用

> **重要**：以下 Prompt 需要在 VS Code Copilot Chat 的 **Agent 模式**下使用（聊天框左下角切换为 `Agent`）。普通聊天模式下 AI 没有文件读写工具，会给出无效回答。

打开 VS Code Copilot Chat（`Ctrl+Alt+I`），切换到 **Agent 模式**，然后输入：

| 输入 | 作用 |
|------|------|
| `/understand-project` | AI 读取扫描报告，深入分析项目，生成 `.superflow/project.md` |
| `/change-code` | 标准代码修改流程：理解需求 → 查阅经验库 → 制定方案 → 评估影响 → 执行 → 验证 |
| `/record-lesson` | 回顾当前对话，提取并记录踩坑、模式和经验教训到 `.superflow/memory/` |

**使用 `/understand-project` 的前提**：先运行过 `superflow scan`，否则 AI 会提示你先扫描。

**使用内置 Agent：**

```
@explorer  分析这个模块的调用链
@reviewer  评估修改 xxx 函数的影响范围
```

- `@explorer` — 只读探索 Agent，帮你快速理解代码库任意部分
- `@reviewer` — 影响评估 Agent，分析修改方案可能影响的文件和风险等级

## 生成的文件结构

```
你的项目/
├── .github/
│   ├── copilot-instructions.md           # 全局工作流指令（AI 每次对话自动读取）
│   ├── prompts/
│   │   ├── understand-project.prompt.md  # /understand-project 触发
│   │   ├── change-code.prompt.md         # /change-code 触发
│   │   └── record-lesson.prompt.md       # /record-lesson 触发
│   ├── skills/
│   │   └── explore/SKILL.md              # 探索模式技能
│   └── agents/
│       ├── explorer.agent.md             # @explorer — 只读探索 Agent
│       └── reviewer.agent.md             # @reviewer — 影响评估 Agent
│
└── .superflow/
    ├── config.yaml                       # CLI 配置
    ├── scan-report.md                    # superflow scan 生成
    ├── project.md                        # /understand-project 生成
    └── memory/
        ├── lessons.md                    # 经验教训
        ├── pitfalls.md                   # 踩坑记录
        └── patterns.md                   # 有效模式
```

## 命令参考

### `superflow init`

初始化 Superflow 工作流到当前项目。

```bash
superflow init                    # 使用当前目录名作为项目名
superflow init --name my-project  # 指定项目名
superflow init --update-prompts   # 仅更新 .github/prompts/ 下的 prompt 文件（修复旧版本）
```

- 已存在的 `.github/` 文件（除 `copilot-instructions.md` 外）会被跳过，不会覆盖
- `copilot-instructions.md` 冲突时交互询问：追加 (`a`) 或跳过 (`s`)

### `superflow scan`

扫描项目结构，生成 `.superflow/scan-report.md`。

```bash
superflow scan
```

扫描内容包括：目录树、检测到的技术栈（`package.json`、`pyproject.toml`、`go.mod` 等）、常见入口文件。自动遵循 `.gitignore` 规则，并跳过 `node_modules/`、`__pycache__/`、`.venv/` 等无关目录。

### `superflow lesson`

记录开发经验到 `.superflow/memory/`。

```bash
superflow lesson                                            # 交互式输入（引导选择类型和内容）
superflow lesson -t pitfall "PyQt5 截图不要保存文件"        # 直接记录踩坑
superflow lesson -t pattern "复杂任务先拆分再逐步执行"      # 直接记录有效模式
superflow lesson -t lesson  "这次重构的经验总结"            # 直接记录经验教训
```

类型说明：
- `pitfall` — 踩坑记录，写入 `.superflow/memory/pitfalls.md`
- `pattern` — 有效模式，写入 `.superflow/memory/patterns.md`
- `lesson`  — 经验教训，写入 `.superflow/memory/lessons.md`

### `superflow status`

查看当前项目的 Superflow 工作流状态。

```bash
superflow status
```

显示内容：
- `project.md` 是否存在及最后更新时间
- `scan-report.md` 是否存在及最后更新时间
- 经验库各文件的条目数（lessons / pitfalls / patterns）
- `.github/skills/` 下的 Skill 文件列表（超过 90 天未更新会标黄提醒）
- Prompt 文件数量、Agent 文件数量

### `superflow uninstall`

从当前项目移除 Superflow 生成的所有文件。

```bash
superflow uninstall
```

执行前会列出将要删除的文件并要求确认，**不会静默删除任何内容**。对于 `.github/copilot-instructions.md`，会单独询问是否删除（因为可能包含你自己写的内容）。

## 工作流概览

```
superflow init → superflow scan → /understand-project → /change-code → /record-lesson
     │                │                  │                    │               │
  生成指令文件     生成扫描报告      AI 生成项目理解     标准化代码修改    积累经验教训
```

推荐在每个新项目或克隆项目后执行前两步，后续通过 Copilot Chat Agent 模式使用。

## 卸载

**从项目中移除 Superflow 生成的文件：**

```bash
cd your-project
superflow uninstall
```

**卸载 superflow CLI 本身：**

```bash
pipx uninstall superflow   # 如果用 pipx 安装
# 或
pip uninstall superflow -y
```

## 依赖

- [Typer](https://typer.tiangolo.com/) — CLI 框架
- [Rich](https://rich.readthedocs.io/) — 终端美化输出
- [PyYAML](https://pyyaml.org/) — YAML 读写
- [pathspec](https://github.com/cpburnz/python-pathspec) — .gitignore 风格路径匹配

## 许可证

MIT
