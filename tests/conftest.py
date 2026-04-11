"""共享 fixtures"""

import os
from pathlib import Path

import pytest


@pytest.fixture
def tmp_project(tmp_path: Path):
    """创建一个临时项目目录，并 cd 进去。测试结束后恢复。"""
    original = os.getcwd()
    os.chdir(tmp_path)
    yield tmp_path
    os.chdir(original)


@pytest.fixture
def initialized_project(tmp_project: Path):
    """一个已经执行过 init 的临时项目。"""
    from superflow.init_cmd import init
    from typer.testing import CliRunner
    from superflow.cli import app

    runner = CliRunner()
    result = runner.invoke(app, ["init"])
    assert result.exit_code == 0
    return tmp_project
