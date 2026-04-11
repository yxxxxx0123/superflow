"""公共工具函数"""

from datetime import datetime
from pathlib import Path

from superflow import __version__

TEMPLATES_DIR = Path(__file__).parent / "templates"


def render_template(content: str, project_name: str) -> str:
    """将模板内容中的占位符替换为实际值。"""
    replacements = {
        "__PROJECT__": project_name,
        "__DATE__": datetime.now().strftime("%Y-%m-%d"),
        "__VERSION__": __version__,
    }
    result = content
    for key, value in replacements.items():
        result = result.replace(key, value)
    return result


def read_template(name: str) -> str:
    """读取模板文件内容。"""
    path = TEMPLATES_DIR / name
    return path.read_text(encoding="utf-8")


def safe_write(path: Path, content: str, *, allow_overwrite: bool = False) -> bool:
    """安全写入文件。如果文件已存在且不允许覆盖，返回 False。"""
    if path.exists() and not allow_overwrite:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def get_project_root() -> Path:
    """获取当前工作目录作为项目根目录。"""
    return Path.cwd()


def get_superflow_dir(root: Path | None = None) -> Path:
    """获取 .superflow 目录路径。"""
    if root is None:
        root = get_project_root()
    return root / ".superflow"


def get_github_dir(root: Path | None = None) -> Path:
    """获取 .github 目录路径。"""
    if root is None:
        root = get_project_root()
    return root / ".github"
