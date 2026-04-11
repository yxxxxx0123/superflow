"""测试 lesson 命令"""

from pathlib import Path

from typer.testing import CliRunner

from superflow.cli import app

runner = CliRunner()


class TestLesson:
    def test_direct_pitfall(self, initialized_project: Path):
        result = runner.invoke(app, ["lesson", "-t", "pitfall", "Windows 路径需要引号"])
        assert result.exit_code == 0
        assert "踩坑记录" in result.output

        content = (initialized_project / ".superflow" / "memory" / "pitfalls.md").read_text(encoding="utf-8")
        assert "Windows 路径需要引号" in content

    def test_direct_pattern(self, initialized_project: Path):
        result = runner.invoke(app, ["lesson", "-t", "pattern", "先 scan 再 code"])
        assert result.exit_code == 0
        assert "有效模式" in result.output

    def test_direct_lesson(self, initialized_project: Path):
        result = runner.invoke(app, ["lesson", "-t", "lesson", "测试很重要"])
        assert result.exit_code == 0
        assert "经验教训" in result.output

    def test_interactive_mode(self, initialized_project: Path):
        """交互模式: 选类型1(pitfall), 输入内容"""
        result = runner.invoke(app, ["lesson"], input="1\n交互测试内容\n")
        assert result.exit_code == 0
        content = (initialized_project / ".superflow" / "memory" / "pitfalls.md").read_text(encoding="utf-8")
        assert "交互测试内容" in content

    def test_empty_content_fails(self, initialized_project: Path):
        result = runner.invoke(app, ["lesson", "-t", "pitfall", "  "])
        assert result.exit_code != 0

    def test_no_init_fails(self, tmp_project: Path):
        result = runner.invoke(app, ["lesson", "-t", "pitfall", "test"])
        assert result.exit_code != 0

    def test_multiple_lessons_append(self, initialized_project: Path):
        runner.invoke(app, ["lesson", "-t", "pitfall", "第一条"])
        runner.invoke(app, ["lesson", "-t", "pitfall", "第二条"])
        content = (initialized_project / ".superflow" / "memory" / "pitfalls.md").read_text(encoding="utf-8")
        assert "第一条" in content
        assert "第二条" in content
