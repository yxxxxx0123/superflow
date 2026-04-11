# Superflow 工作流

## 项目理解
详细项目信息参考 .superflow/project.md（如存在）。
每次开始新任务前，先阅读该文件获取项目上下文。

## 核心工作原则
1. **先理解再动手**: 改代码前先理解涉及的上下文，聚焦关键部分
2. **方案先行**: 制定方案后先评估影响范围（不影响其他功能），再执行
3. **执行后验证**: 代码修改后验证正确性
4. **不确定就问**: 遇到不确定的点主动追问，不猜测
5. **任务拆分**: 任务过大时拆分成可独立完成的小任务

## 经验库
开始工作前查阅以下文件（如存在），避免重蹈覆辙:
- .superflow/memory/pitfalls.md — 已知踩坑
- .superflow/memory/patterns.md — 已验证有效模式
- .superflow/memory/lessons.md — 历史经验教训

## 触发词约定
- 用户说"记录经验"或执行 /record-lesson → 执行经验记录流程
- 用户说"扫描项目"→ 引导用户先运行 `superflow scan`，再执行 /understand-project
