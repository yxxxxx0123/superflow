"""Superflow CLI 主入口"""

import typer

from superflow.init_cmd import init
from superflow.scan_cmd import scan
from superflow.lesson_cmd import lesson
from superflow.status_cmd import status

app = typer.Typer(
    name="superflow",
    help="AI 辅助工作流工具 — 将高级工程师方法论安装到任意项目",
    no_args_is_help=True,
)

app.command()(init)
app.command()(scan)
app.command()(lesson)
app.command()(status)

if __name__ == "__main__":
    app()
