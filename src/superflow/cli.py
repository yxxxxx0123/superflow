"""Superflow CLI 主入口"""

import sys

import typer

# Windows 默认终端为 GBK，Rich 输出 Unicode 字符时会崩溃
# 强制将 stdout/stderr 切换为 UTF-8 编码
if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if sys.stderr.encoding and sys.stderr.encoding.lower() not in ("utf-8", "utf8"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from superflow.init_cmd import init
from superflow.scan_cmd import scan
from superflow.lesson_cmd import lesson
from superflow.status_cmd import status
from superflow.uninstall_cmd import uninstall

app = typer.Typer(
    name="superflow",
    help="AI 辅助工作流工具 — 将高级工程师方法论安装到任意项目",
    no_args_is_help=True,
)

app.command()(init)
app.command()(scan)
app.command()(lesson)
app.command()(status)
app.command()(uninstall)

if __name__ == "__main__":
    app()
