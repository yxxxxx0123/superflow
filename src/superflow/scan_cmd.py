"""superflow scan — 项目扫描"""

import json
from datetime import datetime
from pathlib import Path

import pathspec
import typer
import yaml
from rich import print as rprint

from superflow.utils import get_project_root, get_superflow_dir, safe_write

# 内置默认忽略
DEFAULT_IGNORES = [
    ".git/",
    "node_modules/",
    "__pycache__/",
    "dist/",
    "build/",
    ".venv/",
    "venv/",
    ".env/",
    ".tox/",
    ".mypy_cache/",
    ".pytest_cache/",
    ".next/",
    ".nuxt/",
    "coverage/",
    "*.pyc",
    "*.pyo",
    ".superflow/",
    ".DS_Store",
]

# 技术栈检测文件
TECH_STACK_FILES = {
    "package.json": "Node.js / JavaScript",
    "pyproject.toml": "Python",
    "setup.py": "Python",
    "requirements.txt": "Python",
    "go.mod": "Go",
    "Cargo.toml": "Rust",
    "pom.xml": "Java (Maven)",
    "build.gradle": "Java (Gradle)",
    "Gemfile": "Ruby",
    "composer.json": "PHP",
    "Dockerfile": "Docker",
    "docker-compose.yml": "Docker Compose",
    "docker-compose.yaml": "Docker Compose",
    "Makefile": "Make",
    "CMakeLists.txt": "C/C++ (CMake)",
    "tsconfig.json": "TypeScript",
    ".eslintrc.js": "ESLint",
    ".eslintrc.json": "ESLint",
    "vite.config.ts": "Vite",
    "vite.config.js": "Vite",
    "webpack.config.js": "Webpack",
    "next.config.js": "Next.js",
    "nuxt.config.ts": "Nuxt",
}

# 常见入口文件
ENTRY_FILES = [
    "main.py",
    "app.py",
    "manage.py",
    "index.py",
    "index.ts",
    "index.js",
    "main.ts",
    "main.js",
    "App.tsx",
    "App.jsx",
    "App.vue",
    "main.go",
    "main.rs",
    "Program.cs",
    "Main.java",
    "index.html",
    "server.py",
    "server.ts",
    "server.js",
]

# 文件扩展名 → 语言
EXT_LANG_MAP = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript (React)",
    ".jsx": "JavaScript (React)",
    ".vue": "Vue",
    ".go": "Go",
    ".rs": "Rust",
    ".java": "Java",
    ".rb": "Ruby",
    ".php": "PHP",
    ".cs": "C#",
    ".cpp": "C++",
    ".c": "C",
    ".h": "C/C++ Header",
    ".html": "HTML",
    ".css": "CSS",
    ".scss": "SCSS",
    ".less": "LESS",
    ".json": "JSON",
    ".yaml": "YAML",
    ".yml": "YAML",
    ".md": "Markdown",
    ".sql": "SQL",
    ".sh": "Shell",
    ".bat": "Batch",
    ".ps1": "PowerShell",
}


def _load_ignore_spec(root: Path) -> pathspec.PathSpec:
    """加载三层忽略规则，合并为一个 PathSpec。"""
    patterns = DEFAULT_IGNORES.copy()

    # Layer 2: .gitignore
    gitignore = root / ".gitignore"
    if gitignore.exists():
        for line in gitignore.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                patterns.append(line)

    # Layer 3: 用户自定义
    config_path = root / ".superflow" / "config.yaml"
    if config_path.exists():
        try:
            config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
            if config and "scan" in config:
                patterns.extend(config["scan"].get("ignore", []))
        except Exception:
            pass

    return pathspec.PathSpec.from_lines("gitignore", patterns)


def _load_include_spec(root: Path) -> list[str]:
    """加载强制包含规则。"""
    config_path = root / ".superflow" / "config.yaml"
    if config_path.exists():
        try:
            config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
            if config and "scan" in config:
                return config["scan"].get("include", [])
        except Exception:
            pass
    return []


def _scan_directory_tree(root: Path, spec: pathspec.PathSpec, max_depth: int = 4) -> list[str]:
    """扫描目录树，返回相对路径列表。"""
    tree_lines = []

    def _walk(directory: Path, prefix: str, depth: int):
        if depth > max_depth:
            return
        try:
            entries = sorted(directory.iterdir(), key=lambda e: (not e.is_dir(), e.name.lower()))
        except PermissionError:
            return

        dirs = [e for e in entries if e.is_dir()]
        files = [e for e in entries if e.is_file()]

        for d in dirs:
            rel = d.relative_to(root).as_posix() + "/"
            if spec.match_file(rel):
                continue
            tree_lines.append(f"{prefix}{d.name}/")
            _walk(d, prefix + "  ", depth + 1)

        for f in files:
            rel = f.relative_to(root).as_posix()
            if spec.match_file(rel):
                continue
            tree_lines.append(f"{prefix}{f.name}")

    _walk(root, "", 0)
    return tree_lines


def _count_file_types(root: Path, spec: pathspec.PathSpec) -> dict[str, dict]:
    """统计各语言文件数量和行数。"""
    stats: dict[str, dict] = {}

    for path in root.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if spec.match_file(rel):
            continue

        ext = path.suffix.lower()
        lang = EXT_LANG_MAP.get(ext)
        if lang is None:
            continue

        if lang not in stats:
            stats[lang] = {"files": 0, "lines": 0}
        stats[lang]["files"] += 1

        try:
            lines = len(path.read_text(encoding="utf-8", errors="ignore").splitlines())
            stats[lang]["lines"] += lines
        except Exception:
            pass

    return dict(sorted(stats.items(), key=lambda x: x[1]["lines"], reverse=True))


def _detect_tech_stack(root: Path) -> list[str]:
    """检测技术栈。"""
    detected = []
    seen = set()
    for filename, tech in TECH_STACK_FILES.items():
        if (root / filename).exists() and tech not in seen:
            detected.append(tech)
            seen.add(tech)
    return detected


def _find_entry_files(root: Path, spec: pathspec.PathSpec) -> list[Path]:
    """查找入口文件。"""
    found = []
    for name in ENTRY_FILES:
        # 在根目录找
        candidate = root / name
        if candidate.exists():
            found.append(candidate)
            continue
        # 在 src/ 下找
        candidate = root / "src" / name
        if candidate.exists():
            found.append(candidate)
    return found


def _extract_head(path: Path, max_lines: int = 50) -> str:
    """提取文件前 N 行。"""
    try:
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        return "\n".join(lines[:max_lines])
    except Exception:
        return "(无法读取)"


def _extract_build_commands(root: Path) -> dict[str, str]:
    """从包管理器配置中提取构建/测试命令。"""
    commands = {}

    # package.json
    pkg_json = root / "package.json"
    if pkg_json.exists():
        try:
            data = json.loads(pkg_json.read_text(encoding="utf-8"))
            scripts = data.get("scripts", {})
            if scripts:
                for key in ["dev", "start", "build", "test", "lint"]:
                    if key in scripts:
                        commands[f"npm run {key}"] = scripts[key]
        except Exception:
            pass

    # pyproject.toml (scripts section)
    pyproject = root / "pyproject.toml"
    if pyproject.exists():
        try:
            content = pyproject.read_text(encoding="utf-8")
            # 简单提取 [project.scripts] 部分
            if "[project.scripts]" in content:
                commands["(见 pyproject.toml [project.scripts])"] = ""
            if "pytest" in content:
                commands["pytest"] = "运行测试"
        except Exception:
            pass

    # Makefile
    makefile = root / "Makefile"
    if makefile.exists():
        try:
            content = makefile.read_text(encoding="utf-8", errors="ignore")
            for line in content.splitlines():
                if line and not line.startswith("\t") and not line.startswith("#") and ":" in line:
                    target = line.split(":")[0].strip()
                    if target and not target.startswith("."):
                        commands[f"make {target}"] = ""
        except Exception:
            pass

    return commands


def _extract_readme(root: Path, max_lines: int = 100) -> str | None:
    """提取 README 前 N 行。"""
    for name in ["README.md", "README.rst", "README.txt", "README"]:
        readme = root / name
        if readme.exists():
            return _extract_head(readme, max_lines)
    return None


def _find_config_files(root: Path, spec: pathspec.PathSpec) -> list[str]:
    """列出关键配置文件。"""
    config_patterns = [
        "*.config.js", "*.config.ts", "*.config.mjs",
        ".env.example", ".env.local",
        "settings.py", "config.py", "conf.py",
    ]
    found = []

    for path in root.iterdir():
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if spec.match_file(rel):
            continue
        name = path.name
        if name in TECH_STACK_FILES or name.startswith(".") and name.endswith(("rc", "rc.js", "rc.json", "rc.yaml", "rc.yml")):
            found.append(rel)

    # 也检查 config/ 目录
    config_dir = root / "config"
    if config_dir.is_dir():
        for path in config_dir.iterdir():
            if path.is_file():
                found.append(path.relative_to(root).as_posix())

    return sorted(found)


def run_scan(root: Path) -> None:
    """执行项目扫描，输出 scan-report.md。"""
    spec = _load_ignore_spec(root)

    sections = []
    sections.append(f"# 项目扫描报告")
    sections.append(f"")
    sections.append(f"> 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    sections.append(f"> 项目路径: {root}")
    sections.append("")

    # 1. 技术栈
    tech = _detect_tech_stack(root)
    sections.append("## 技术栈检测")
    if tech:
        for t in tech:
            sections.append(f"- {t}")
    else:
        sections.append("- (未检测到已知技术栈)")
    sections.append("")

    # 2. 文件类型统计
    file_stats = _count_file_types(root, spec)
    sections.append("## 文件类型统计")
    sections.append("")
    sections.append("| 语言 | 文件数 | 代码行数 |")
    sections.append("| ---- | ------ | -------- |")
    for lang, info in file_stats.items():
        sections.append(f"| {lang} | {info['files']} | {info['lines']} |")
    sections.append("")

    # 3. 目录树
    tree = _scan_directory_tree(root, spec)
    sections.append("## 目录结构")
    sections.append("```")
    for line in tree[:200]:  # 限制输出行数
        sections.append(line)
    if len(tree) > 200:
        sections.append(f"... (共 {len(tree)} 项，已截断)")
    sections.append("```")
    sections.append("")

    # 4. 入口文件
    entries = _find_entry_files(root, spec)
    sections.append("## 入口文件")
    if entries:
        for entry in entries:
            rel = entry.relative_to(root).as_posix()
            sections.append(f"### {rel}")
            sections.append("```")
            sections.append(_extract_head(entry, 50))
            sections.append("```")
            sections.append("")
    else:
        sections.append("- (未找到常见入口文件)")
        sections.append("")

    # 5. 构建/测试命令
    commands = _extract_build_commands(root)
    sections.append("## 构建/测试命令")
    if commands:
        for cmd, desc in commands.items():
            if desc:
                sections.append(f"- `{cmd}` — {desc}")
            else:
                sections.append(f"- `{cmd}`")
    else:
        sections.append("- (未检测到)")
    sections.append("")

    # 6. README 摘要
    readme = _extract_readme(root)
    sections.append("## README 摘要")
    if readme:
        sections.append("```markdown")
        sections.append(readme)
        sections.append("```")
    else:
        sections.append("- (未找到 README)")
    sections.append("")

    # 7. 配置文件
    configs = _find_config_files(root, spec)
    sections.append("## 配置文件")
    if configs:
        for c in configs:
            sections.append(f"- {c}")
    else:
        sections.append("- (未找到)")
    sections.append("")

    # 写入文件
    report_content = "\n".join(sections)
    report_path = get_superflow_dir(root) / "scan-report.md"
    safe_write(report_path, report_content, allow_overwrite=True)
    rprint(f"  [green]✓ 扫描报告已生成: .superflow/scan-report.md[/green]")


def scan() -> None:
    """扫描当前项目结构，生成扫描报告。"""
    root = get_project_root()
    rprint("[bold blue]Superflow scan[/bold blue]")
    rprint()
    run_scan(root)
