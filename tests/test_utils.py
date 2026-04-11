"""测试 utils 模块"""

from pathlib import Path

from superflow.utils import render_template, read_template, safe_write, TEMPLATES_DIR


class TestRenderTemplate:
    def test_replaces_project(self):
        result = render_template("Hello __PROJECT__", "myapp")
        assert result == "Hello myapp"

    def test_replaces_version(self):
        from superflow import __version__
        result = render_template("v__VERSION__", "x")
        assert result == f"v{__version__}"

    def test_replaces_date(self):
        result = render_template("__DATE__", "x")
        # 格式: YYYY-MM-DD
        assert len(result) == 10
        assert result[4] == "-"

    def test_no_placeholder(self):
        result = render_template("no change", "x")
        assert result == "no change"


class TestReadTemplate:
    def test_reads_existing_template(self):
        content = read_template("config.yaml")
        assert "__PROJECT__" in content

    def test_missing_template_raises(self):
        import pytest
        with pytest.raises(FileNotFoundError):
            read_template("nonexistent.md")


class TestSafeWrite:
    def test_creates_file(self, tmp_path: Path):
        target = tmp_path / "sub" / "file.txt"
        assert safe_write(target, "hello")
        assert target.read_text() == "hello"

    def test_skips_existing(self, tmp_path: Path):
        target = tmp_path / "file.txt"
        target.write_text("original")
        assert not safe_write(target, "new")
        assert target.read_text() == "original"

    def test_overwrites_when_allowed(self, tmp_path: Path):
        target = tmp_path / "file.txt"
        target.write_text("original")
        assert safe_write(target, "new", allow_overwrite=True)
        assert target.read_text() == "new"


class TestTemplatesDir:
    def test_templates_exist(self):
        assert TEMPLATES_DIR.is_dir()
        expected = [
            "copilot-instructions.md",
            "config.yaml",
            "lessons.md",
            "pitfalls.md",
            "patterns.md",
        ]
        for name in expected:
            assert (TEMPLATES_DIR / name).exists(), f"模板缺失: {name}"
