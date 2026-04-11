"""superflow lesson — 经验记录"""

from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Optional

import typer
from rich import print as rprint
from rich.prompt import Prompt

from superflow.utils import get_project_root, get_superflow_dir


class LessonType(str, Enum):
    pitfall = "pitfall"
    pattern = "pattern"
    lesson = "lesson"


LESSON_FILE_MAP = {
    LessonType.pitfall: "pitfalls.md",
    LessonType.pattern: "patterns.md",
    LessonType.lesson: "lessons.md",
}

LESSON_LABEL_MAP = {
    LessonType.pitfall: "踩坑记录",
    LessonType.pattern: "有效模式",
    LessonType.lesson: "经验教训",
}


def _append_lesson(root: Path, lesson_type: LessonType, content: str) -> None:
    """追加一条经验到对应文件。"""
    memory_dir = get_superflow_dir(root) / "memory"
    if not memory_dir.exists():
        rprint("[red]错误: .superflow/memory/ 不存在，请先运行 superflow init[/red]")
        raise typer.Exit(1)

    target = memory_dir / LESSON_FILE_MAP[lesson_type]
    date_str = datetime.now().strftime("%Y-%m-%d")

    entry = f"\n### [{date_str}] {content}\n"

    with open(target, "a", encoding="utf-8") as f:
        f.write(entry)

    label = LESSON_LABEL_MAP[lesson_type]
    rprint(f"[green]✓ 已记录到 {label}: .superflow/memory/{LESSON_FILE_MAP[lesson_type]}[/green]")


def lesson(
    lesson_type: Optional[LessonType] = typer.Option(
        None, "--type", "-t", help="经验类型: pitfall / pattern / lesson"
    ),
    content: Optional[str] = typer.Argument(None, help="经验内容"),
) -> None:
    """记录开发经验。"""
    root = get_project_root()

    # 交互式模式：未提供参数时
    if lesson_type is None:
        rprint("[bold blue]Superflow lesson[/bold blue] — 记录经验")
        rprint()
        rprint("  [1] pitfall — 踩坑记录")
        rprint("  [2] pattern — 有效模式")
        rprint("  [3] lesson  — 经验教训")
        rprint()

        choice = Prompt.ask("选择类型", choices=["1", "2", "3"])
        type_map = {"1": LessonType.pitfall, "2": LessonType.pattern, "3": LessonType.lesson}
        lesson_type = type_map[choice]

    if content is None:
        content = Prompt.ask("输入经验内容")

    if not content.strip():
        rprint("[red]错误: 内容不能为空[/red]")
        raise typer.Exit(1)

    _append_lesson(root, lesson_type, content.strip())
