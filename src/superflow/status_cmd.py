"""superflow status — 查看状态"""

import re
from datetime import datetime, timedelta
from pathlib import Path

import typer
from rich import print as rprint
from rich.table import Table

from superflow.utils import get_github_dir, get_project_root, get_superflow_dir


def _count_entries(path: Path) -> int:
    """统计 markdown 文件中的条目数（以 ### 开头的行）。"""
    if not path.exists():
        return 0
    content = path.read_text(encoding="utf-8", errors="ignore")
    return len(re.findall(r"^### ", content, re.MULTILINE))


def _file_age_days(path: Path) -> int | None:
    """返回文件最后修改距今天数。"""
    if not path.exists():
        return None
    mtime = datetime.fromtimestamp(path.stat().st_mtime)
    return (datetime.now() - mtime).days


def status() -> None:
    """查看 Superflow 工作流状态。"""
    root = get_project_root()
    sf_dir = get_superflow_dir(root)
    gh_dir = get_github_dir(root)

    if not sf_dir.exists():
        rprint("[red]当前项目未初始化 Superflow。运行 `superflow init` 开始。[/red]")
        raise typer.Exit(1)

    rprint("[bold blue]Superflow status[/bold blue]")
    rprint()

    # 1. 项目理解文档
    project_md = sf_dir / "project.md"
    if project_md.exists():
        age = _file_age_days(project_md)
        rprint(f"  [green]✓[/green] project.md — 最后更新: {age} 天前")
    else:
        rprint("  [yellow]⚠[/yellow] project.md — 不存在（运行 /understand-project 生成）")
    rprint()

    # 2. 扫描报告
    scan_report = sf_dir / "scan-report.md"
    if scan_report.exists():
        age = _file_age_days(scan_report)
        rprint(f"  [green]✓[/green] scan-report.md — 最后更新: {age} 天前")
    else:
        rprint("  [yellow]⚠[/yellow] scan-report.md — 不存在（运行 superflow scan 生成）")
    rprint()

    # 3. Memory 统计
    rprint("  [bold]经验库:[/bold]")
    memory_dir = sf_dir / "memory"
    for name, label in [("lessons.md", "教训"), ("pitfalls.md", "踩坑"), ("patterns.md", "模式")]:
        path = memory_dir / name
        count = _count_entries(path)
        rprint(f"    {label}: {count} 条")
    rprint()

    # 4. Skill 文件
    skills_dir = gh_dir / "skills"
    if skills_dir.exists():
        rprint("  [bold]Skills:[/bold]")
        for skill_dir in sorted(skills_dir.iterdir()):
            if not skill_dir.is_dir():
                continue
            skill_file = skill_dir / "SKILL.md"
            if skill_file.exists():
                age = _file_age_days(skill_file)
                warn = " [yellow](超过 90 天未更新)[/yellow]" if age and age > 90 else ""
                rprint(f"    {skill_dir.name}/ — {age} 天前{warn}")
        rprint()

    # 5. Prompt 和 Agent 文件
    prompts_dir = gh_dir / "prompts"
    if prompts_dir.exists():
        prompt_count = len(list(prompts_dir.glob("*.prompt.md")))
        rprint(f"  [bold]Prompts:[/bold] {prompt_count} 个")

    agents_dir = gh_dir / "agents"
    if agents_dir.exists():
        agent_count = len(list(agents_dir.glob("*.agent.md")))
        rprint(f"  [bold]Agents:[/bold] {agent_count} 个")
