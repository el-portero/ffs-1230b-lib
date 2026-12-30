import os
import subprocess
import sys
from pathlib import Path

SRC = str(Path(__file__).resolve().parent.parent / "src")


def run_cli(*args):
    env = dict(os.environ)
    env["PYTHONPATH"] = SRC
    return subprocess.run(
        [sys.executable, "-B", "-m", "slugkit", *args],
        capture_output=True,
        check=False,
        text=True,
        env=env,
    )


def test_hello_world():
    result = run_cli("Hello, World!")
    assert result.returncode == 0
    assert result.stdout == "hello-world\n"


def test_max_length_truncates():
    result = run_cli("--max-length", "5", "Hello, World!")
    assert result.returncode == 0
    assert result.stdout == "hello\n"


def test_empty_slug_prints_empty_line():
    result = run_cli("!!!")
    assert result.returncode == 0
    assert result.stdout == "\n"


def test_missing_argument_exits_2():
    result = run_cli()
    assert result.returncode == 2


def test_max_length_below_one_exits_2():
    result = run_cli("--max-length", "0", "abc")
    assert result.returncode == 2
    assert "Traceback" not in result.stderr
