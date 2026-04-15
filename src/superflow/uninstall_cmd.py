"""superflow uninstall — 卸载 Superflow 工作流"""

import shutil
from pathlib import Path

import typer
from rich import print as rprint
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn

from superflow.utils import get_project_root

# Superflow 生成的 .github/ 文件（不含 copilot-instructions.md，单独处理）
GITHUB_FILES_TO_REMOVE = [
    ".github/prompts/understand-project.prompt.md",
    ".github/prompts/change-code.prompt.md",
    ".github/prompts/record-lesson.prompt.md",
    ".github/skills/explore/SKILL.md",
    ".github/agents/explorer.agent.md",
    ".github/agents/reviewer.agent.md",
]

# 可能变空的目录，卸载后尝试删除
DIRS_TO_CLEANUP = [
    ".github/prompts",
    ".github/skills/explore",
    ".github/skills",
    ".github/agents",
]


def _remove_if_empty(path: Path) -> None:
    """如果目录为空则删除。"""
    if path.is_dir() and not any(path.iterdir()):
        path.rmdir()


def uninstall() -> None:
    """从当前项目卸载 Superflow 工作流文件。"""
    root = get_project_root()
    sf_dir = root / ".superflow"

    if not sf_dir.exists():
        rprint("[yellow]当前项目未检测到 Superflow（.superflow/ 不存在）。[/yellow]")
        raise typer.Exit(0)

    rprint("[bold red]Superflow uninstall[/bold red] — 即将移除以下内容：")
    rprint()
    rprint(f"  [red]✗[/red] .superflow/  （扫描报告、项目理解文档、经验库）")
    for rel in GITHUB_FILES_TO_REMOVE:
        if (root / rel).exists():
            rprint(f"  [red]✗[/red] {rel}")

    copilot_md = root / ".github" / "copilot-instructions.md"
    remove_copilot = False
    if copilot_md.exists():
        rprint()
        rprint(f"  [yellow]⚠[/yellow]  .github/copilot-instructions.md 已存在")
        rprint("     该文件可能包含你自己的内容，是否一并删除？")
        choice = typer.prompt("     [y]删除 / [n]保留", default="n")
        remove_copilot = choice.lower() == "y"

    rprint()
    confirm = typer.confirm("确认卸载？", default=False)
    if not confirm:
        rprint("[dim]已取消。[/dim]")
        raise typer.Exit(0)

    rprint()

    total = 1 + len([f for f in GITHUB_FILES_TO_REMOVE if (root / f).exists()])
    if remove_copilot:
        total += 1

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
    ) as progress:
        task = progress.add_task("卸载中...", total=total)

        # 1. 删除 .superflow/
        shutil.rmtree(sf_dir)
        progress.advance(task)

        # 2. 删除 .github/ 生成文件
        for rel in GITHUB_FILES_TO_REMOVE:
            target = root / rel
            if target.exists():
                target.unlink()
                progress.advance(task)

        # 3. copilot-instructions.md
        if remove_copilot and copilot_md.exists():
            copilot_md.unlink()
            progress.advance(task)

        # 4. 清理空目录
        for rel_dir in DIRS_TO_CLEANUP:
            _remove_if_empty(root / rel_dir)

    rprint()
    rprint("[bold green]✓ 卸载完成[/bold green]")
    rprint()
    rprint("[dim]提示: 如需重新初始化，运行 superflow init[/dim]")
