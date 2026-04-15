"""superflow init — 初始化项目"""

from pathlib import Path

import typer
from rich import print as rprint
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn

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

# 允许被 --update-prompts 覆盖的 prompt 文件
PROMPT_FILES = {
    "understand-project.prompt.md": ".github/prompts/understand-project.prompt.md",
    "change-code.prompt.md": ".github/prompts/change-code.prompt.md",
    "record-lesson.prompt.md": ".github/prompts/record-lesson.prompt.md",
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
    update_prompts: bool = typer.Option(
        False, "--update-prompts", "-u", help="覆盖更新 .github/prompts/ 下的 prompt 文件（修复旧版本）"
    ),
) -> None:
    """初始化 Superflow 工作流到当前项目。"""
    root = get_project_root()

    if update_prompts:
        _update_prompts(root)
        return


    if project_name is None:
        project_name = root.name

    rprint(f"[bold blue]Superflow init[/bold blue] — 项目: {project_name}")
    rprint()

    github_dir = get_github_dir(root)
    copilot_instructions = root / ".github" / "copilot-instructions.md"
    superflow_dir = get_superflow_dir(root)

    total_steps = len(GITHUB_FILES) + len(SUPERFLOW_FILES)

    # copilot-instructions.md 冲突需提前询问（不能在 Progress 内交互）
    copilot_action = "create"
    if copilot_instructions.exists():
        rprint(f"  [yellow]⚠ .github/copilot-instructions.md 已存在[/yellow]")
        choice = typer.prompt("    选择操作: [a]追加 / [s]跳过", default="s")
        copilot_action = "append" if choice.lower() == "a" else "skip"
        rprint()

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
    ) as progress:
        task = progress.add_task("初始化文件...", total=total_steps)

        # 1. 处理 .github/ 文件
        for template_name, rel_path in GITHUB_FILES.items():
            target = root / rel_path
            content = render_template(read_template(template_name), project_name)
            progress.update(task, description=f"写入 {rel_path}")

            if target.exists():
                if target == copilot_instructions:
                    if copilot_action == "append":
                        existing = target.read_text(encoding="utf-8")
                        target.write_text(existing + "\n\n" + content, encoding="utf-8")
                # 其余文件已存在则跳过
            else:
                safe_write(target, content, allow_overwrite=False)

            progress.advance(task)

        # 2. 处理 .superflow/ 文件
        for template_name, rel_path in SUPERFLOW_FILES.items():
            target = root / rel_path
            content = render_template(read_template(template_name), project_name)
            progress.update(task, description=f"写入 {rel_path}")

            if not target.exists():
                safe_write(target, content, allow_overwrite=False)

            progress.advance(task)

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


def _update_prompts(root: Path) -> None:
    """覆盖更新 .github/prompts/ 下的 prompt 文件到最新版本。"""
    project_name = root.name
    rprint(f"[bold blue]Superflow init --update-prompts[/bold blue] — 更新 prompt 文件")
    rprint()

    updated = []
    skipped = []
    for template_name, rel_path in PROMPT_FILES.items():
        target = root / rel_path
        content = render_template(read_template(template_name), project_name)
        if target.exists():
            target.write_text(content, encoding="utf-8")
            updated.append(rel_path)
        else:
            skipped.append(rel_path)

    for path in updated:
        rprint(f"  [green]✓ 更新[/green] {path}")
    for path in skipped:
        rprint(f"  [dim]- 跳过（不存在）[/dim] {path}")

    rprint()
    rprint("[bold green]✓ Prompt 文件已更新[/bold green]")
    rprint("[dim]重新打开 VS Code，/understand-project、/change-code、/record-lesson 即可使用新版本。[/dim]")

