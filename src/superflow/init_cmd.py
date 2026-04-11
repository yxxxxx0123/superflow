"""superflow init — 初始化项目"""

from pathlib import Path

import typer
from rich import print as rprint

from superflow.utils import (
    get_github_dir,
    get_project_root,
    get_superflow_dir,
    read_template,
    render_template,
    safe_write,
)


# 模板文件 → 目标路径的映射
GITHUB_FILES = {
    "copilot-instructions.md": ".github/copilot-instructions.md",
    "understand-project.prompt.md": ".github/prompts/understand-project.prompt.md",
    "change-code.prompt.md": ".github/prompts/change-code.prompt.md",
    "record-lesson.prompt.md": ".github/prompts/record-lesson.prompt.md",
    "explore-skill.md": ".github/skills/explore/SKILL.md",
    "explorer-agent.md": ".github/agents/explorer.agent.md",
    "reviewer-agent.md": ".github/agents/reviewer.agent.md",
}

SUPERFLOW_FILES = {
    "config.yaml": ".superflow/config.yaml",
    "lessons.md": ".superflow/memory/lessons.md",
    "pitfalls.md": ".superflow/memory/pitfalls.md",
    "patterns.md": ".superflow/memory/patterns.md",
}


def init(
    project_name: str = typer.Option(
        None, "--name", "-n", help="项目名称（默认使用目录名）"
    ),
) -> None:
    """初始化 Superflow 工作流到当前项目。"""
    root = get_project_root()

    if project_name is None:
        project_name = root.name

    rprint(f"[bold blue]Superflow init[/bold blue] — 项目: {project_name}")
    rprint()

    # 1. 处理 .github/ 文件
    github_dir = get_github_dir(root)
    copilot_instructions = root / ".github" / "copilot-instructions.md"

    for template_name, rel_path in GITHUB_FILES.items():
        target = root / rel_path
        content = render_template(read_template(template_name), project_name)

        if target.exists():
            # 特殊处理 copilot-instructions.md：提供追加选项
            if target == copilot_instructions:
                rprint(
                    f"  [yellow]⚠ {rel_path} 已存在[/yellow]"
                )
                choice = typer.prompt(
                    "    选择操作: [a]追加 / [s]跳过",
                    default="s",
                )
                if choice.lower() == "a":
                    existing = target.read_text(encoding="utf-8")
                    target.write_text(
                        existing + "\n\n" + content, encoding="utf-8"
                    )
                    rprint(f"  [green]✓ {rel_path} — 已追加[/green]")
                else:
                    rprint(f"  [dim]  {rel_path} — 跳过[/dim]")
            else:
                rprint(f"  [dim]  {rel_path} — 已存在，跳过[/dim]")
        else:
            safe_write(target, content, allow_overwrite=False)
            rprint(f"  [green]✓ {rel_path}[/green]")

    # 2. 处理 .superflow/ 文件
    superflow_dir = get_superflow_dir(root)

    for template_name, rel_path in SUPERFLOW_FILES.items():
        target = root / rel_path
        content = render_template(read_template(template_name), project_name)

        if target.exists():
            rprint(f"  [dim]  {rel_path} — 已存在，跳过[/dim]")
        else:
            safe_write(target, content, allow_overwrite=False)
            rprint(f"  [green]✓ {rel_path}[/green]")

    rprint()
    rprint("[bold green]✓ 初始化完成[/bold green]")
    rprint()

    # 3. 自动执行 scan
    rprint("[blue]正在扫描项目...[/blue]")
    from superflow.scan_cmd import run_scan

    run_scan(root)

    rprint()
    rprint("[bold]下一步:[/bold]")
    rprint("  在 VS Code Copilot 对话中执行 [bold cyan]/understand-project[/bold cyan] 完成 AI 项目理解")
