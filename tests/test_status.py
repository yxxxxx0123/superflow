"""测试 status 命令"""

from pathlib import Path

from typer.testing import CliRunner

from superflow.cli import app
from superflow.status_cmd import _count_entries, _file_age_days

runner = CliRunner()


class TestCountEntries:
    def test_counts_headers(self, tmp_path: Path):
        f = tmp_path / "test.md"
        f.write_text("# Title\n\n### entry1\ntext\n### entry2\n")
        assert _count_entries(f) == 2

    def test_zero_entries(self, tmp_path: Path):
        f = tmp_path / "test.md"
        f.write_text("# Title\nno entries here\n")
        assert _count_entries(f) == 0

    def test_missing_file(self, tmp_path: Path):
        assert _count_entries(tmp_path / "nope.md") == 0


class TestFileAgeDays:
    def test_existing_file(self, tmp_path: Path):
        f = tmp_path / "test.md"
        f.write_text("x")
        age = _file_age_days(f)
        assert age is not None
        assert age == 0

    def test_missing_file(self, tmp_path: Path):
        assert _file_age_days(tmp_path / "nope.md") is None


class TestStatusCommand:
    def test_status_after_init(self, initialized_project: Path):
        result = runner.invoke(app, ["status"])
        assert result.exit_code == 0
        assert "project.md" in result.output
        assert "scan-report.md" in result.output
        assert "Prompts" in result.output
        assert "Agents" in result.output

    def test_status_without_init(self, tmp_project: Path):
        result = runner.invoke(app, ["status"])
        assert result.exit_code != 0

    def test_status_shows_lesson_count(self, initialized_project: Path):
        # 添加一条 lesson 后验证 count
        runner.invoke(app, ["lesson", "-t", "pitfall", "test entry"])
        result = runner.invoke(app, ["status"])
        assert result.exit_code == 0
        assert "踩坑" in result.output
