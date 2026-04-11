"""测试 init 命令"""

from pathlib import Path

from typer.testing import CliRunner

from superflow.cli import app

runner = CliRunner()


class TestInit:
    def test_creates_all_files(self, tmp_project: Path):
        result = runner.invoke(app, ["init"])
        assert result.exit_code == 0

        # .github 文件
        assert (tmp_project / ".github" / "copilot-instructions.md").exists()
        assert (tmp_project / ".github" / "prompts" / "understand-project.prompt.md").exists()
        assert (tmp_project / ".github" / "prompts" / "change-code.prompt.md").exists()
        assert (tmp_project / ".github" / "prompts" / "record-lesson.prompt.md").exists()
        assert (tmp_project / ".github" / "skills" / "explore" / "SKILL.md").exists()
        assert (tmp_project / ".github" / "agents" / "explorer.agent.md").exists()
        assert (tmp_project / ".github" / "agents" / "reviewer.agent.md").exists()

        # .superflow 文件
        assert (tmp_project / ".superflow" / "config.yaml").exists()
        assert (tmp_project / ".superflow" / "memory" / "lessons.md").exists()
        assert (tmp_project / ".superflow" / "memory" / "pitfalls.md").exists()
        assert (tmp_project / ".superflow" / "memory" / "patterns.md").exists()

        # scan-report 应由 init 自动生成
        assert (tmp_project / ".superflow" / "scan-report.md").exists()

    def test_renders_project_name(self, tmp_project: Path):
        result = runner.invoke(app, ["init", "--name", "test-app"])
        assert result.exit_code == 0
        assert "test-app" in result.output

        config = (tmp_project / ".superflow" / "config.yaml").read_text(encoding="utf-8")
        assert "test-app" in config

    def test_skip_existing_files(self, initialized_project: Path):
        """第二次 init 应跳过已有文件（copilot-instructions 输入 s 跳过）"""
        result = runner.invoke(app, ["init"], input="s\n")
        assert result.exit_code == 0
        assert "已存在" in result.output

    def test_append_copilot_instructions(self, initialized_project: Path):
        """选择追加 copilot-instructions"""
        original = (initialized_project / ".github" / "copilot-instructions.md").read_text(encoding="utf-8")
        result = runner.invoke(app, ["init"], input="a\n")
        assert result.exit_code == 0
        updated = (initialized_project / ".github" / "copilot-instructions.md").read_text(encoding="utf-8")
        assert len(updated) > len(original)
