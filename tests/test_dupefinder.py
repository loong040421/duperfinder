import os
import subprocess
import sys
from pathlib import Path


SCRIPT =Path(__file__).resolve().parent.parent /"dupefinder.py"

def run_dupefinder(folder, *args, answer=""):
    result =subprocess.run(
        [sys.executable, str(SCRIPT), str(folder), *args],
        input=answer,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )
    return result.stdout


def test_reports_duplicates(tmp_path):
    (tmp_path / "a.txt").write_text("hello", encoding="utf-8")
    (tmp_path / "b.txt").write_text("hello", encoding="utf-8")
    (tmp_path / "c.txt").write_text("world", encoding="utf-8")

    out = run_dupefinder(tmp_path)

    assert "找到1组重复文件" in out
    assert "a.txt" in out
    assert "b.txt" in out
    assert "c.txt" not in out
    assert (tmp_path / "a.txt").exists()
    assert (tmp_path / "b.txt").exists()


def test_no_duplicates(tmp_path):
    (tmp_path / "a.txt").write_text("aaa", encoding="utf-8")
    (tmp_path / "b.txt").write_text("bbb", encoding="utf-8")

    out =run_dupefinder(tmp_path)

    assert "没有找到重复文件" in out


def test_empty_folder(tmp_path):
    out = run_dupefinder(tmp_path)
    assert "没有找到重复文件" in out


def test_apply_needs_yes(tmp_path):
    (tmp_path / "a.txt").write_text("same", encoding="utf-8")
    (tmp_path / "b.txt").write_text("same", encoding="utf-8")

    out =run_dupefinder(tmp_path,"--apply", answer="no\n")

    assert "已取消" in out
    assert (tmp_path / "a.txt").exists()
    assert (tmp_path / "b.txt").exists()



def test_apply_deletes_copies(tmp_path):
    (tmp_path / "a.txt").write_text("same", encoding="utf-8")
    (tmp_path / "b.txt").write_text("same", encoding="utf-8")
    
    out =run_dupefinder(tmp_path, "--apply",answer="yes\n")
    assert "已删除" in out
    assert len(list(tmp_path.iterdir())) ==1