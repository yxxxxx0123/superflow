"""测试 scan 命令"""

from pathlib import Path

from typer.testing import CliRunner

from superflow.cli import app
from superflow.scan_cmd import (
    _detect_tech_stack,
    _load_ignore_spec,
    _scan_directory_tree,
    _count_file_types,
    _find_entry_files,
    _extract_build_commands,
    run_scan,
)

runner = CliRunner()


class TestIgnoreSpec:
    def test_default_ignores(self, tmp_project: Path):
        spec = _load_ignore_spec(tmp_project)
        assert spec.match_file("node_modules/foo.js")
        assert spec.match_file("__pycache__/x.pyc")
        assert spec.match_file(".git/config")

    def test_respects_gitignore(self, tmp_project: Path):
        (tmp_project / ".gitignore").write_text("*.log\nbuild/\n")
        spec = _load_ignore_spec(tmp_project)
        assert spec.match_file("app.log")
        assert spec.match_file("build/output.js")

    def test_respects_config_yaml(self, tmp_project: Path):
        sf = tmp_project / ".superflow"
        sf.mkdir()
        (sf / "config.yaml").write_text("scan:\n  ignore:\n    - '*.tmp'\n")
        spec = _load_ignore_spec(tmp_project)
        assert spec.match_file("data.tmp")


class TestDetectTechStack:
    def test_detects_python(self, tmp_project: Path):
        (tmp_project / "pyproject.toml").write_text("[project]\nname='x'\n")
        result = _detect_tech_stack(tmp_project)
        assert "Python" in result

    def test_detects_node(self, tmp_project: Path):
        (tmp_project / "package.json").write_text('{"name": "x"}')
        result = _detect_tech_stack(tmp_project)
        assert "Node.js / JavaScript" in result

    def test_empty_project(self, tmp_project: Path):
        result = _detect_tech_stack(tmp_project)
        assert result == []


class TestDirectoryTree:
    def test_lists_files(self, tmp_project: Path):
        (tmp_project / "src").mkdir()
        (tmp_project / "src" / "main.py").write_text("pass")
        spec = _load_ignore_spec(tmp_project)
        tree = _scan_directory_tree(tmp_project, spec)
        assert any("src/" in line for line in tree)
        assert any("main.py" in line for line in tree)

    def test_ignores_node_modules(self, tmp_project: Path):
        nm = tmp_project / "node_modules" / "pkg"
        nm.mkdir(parents=True)
        (nm / "index.js").write_text("")
        spec = _load_ignore_spec(tmp_project)
        tree = _scan_directory_tree(tmp_project, spec)
        assert not any("node_modules" in line for line in tree)


class TestCountFileTypes:
    def test_counts_python(self, tmp_project: Path):
        (tmp_project / "app.py").write_text("print('hello')\nprint('world')\n")
        spec = _load_ignore_spec(tmp_project)
        stats = _count_file_types(tmp_project, spec)
        assert "Python" in stats
        assert stats["Python"]["files"] == 1
        assert stats["Python"]["lines"] == 2


class TestFindEntryFiles:
    def test_finds_main_py(self, tmp_project: Path):
        (tmp_project / "main.py").write_text("pass")
        spec = _load_ignore_spec(tmp_project)
        entries = _find_entry_files(tmp_project, spec)
        assert any(e.name == "main.py" for e in entries)

    def test_finds_src_main(self, tmp_project: Path):
        (tmp_project / "src").mkdir()
        (tmp_project / "src" / "index.ts").write_text("")
        spec = _load_ignore_spec(tmp_project)
        entries = _find_entry_files(tmp_project, spec)
        assert any(e.name == "index.ts" for e in entries)


class TestExtractBuildCommands:
    def test_extracts_npm_scripts(self, tmp_project: Path):
        (tmp_project / "package.json").write_text(
            '{"scripts": {"dev": "vite", "build": "tsc", "test": "jest"}}'
        )
        cmds = _extract_build_commands(tmp_project)
        assert "npm run dev" in cmds
        assert "npm run build" in cmds
        assert "npm run test" in cmds

    def test_extracts_makefile_targets(self, tmp_project: Path):
        (tmp_project / "Makefile").write_text("build:\n\tgo build\ntest:\n\tgo test\n")
        cmds = _extract_build_commands(tmp_project)
        assert "make build" in cmds
        assert "make test" in cmds


class TestRunScan:
    def test_generates_report(self, tmp_project: Path):
        sf = tmp_project / ".superflow"
        sf.mkdir()
        (tmp_project / "app.py").write_text("print('hi')")
        run_scan(tmp_project)
        report = sf / "scan-report.md"
        assert report.exists()
        content = report.read_text(encoding="utf-8")
        assert "# 项目扫描报告" in content
        assert "Python" in content


class TestScanCommand:
    def test_scan_cli(self, initialized_project: Path):
        result = runner.invoke(app, ["scan"])
        assert result.exit_code == 0
        assert "扫描报告已生成" in result.output
