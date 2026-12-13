#!/usr/bin/env python3
"""Tests for main.py: gate format + stale-file safety."""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def run_main(out_path):
    env = dict(os.environ, OUTPUT_PATH=out_path)
    subprocess.run(
        [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
        check=True, env=env, cwd=HERE,
    )


def test_entry():
    with tempfile.TemporaryDirectory() as tmp:
        stale = os.path.join(tmp, "stale.txt")
        with open(stale, "w", encoding="utf-8") as f:
            f.write("keep me\n")
        out = os.path.join(tmp, "nested", "entry.txt")
        run_main(out)

        with open(stale, encoding="utf-8") as f:
            assert f.read() == "keep me\n", "stale file touched"
        with open(out, encoding="utf-8") as f:
            raw = f.read()

        lines = raw.splitlines()
        assert len(lines) == 1, lines
        line = lines[0]
        assert 1 <= len(line) <= 160, len(line)
        assert line.count("$") == 1, line
        assert "Dec 18" in line, line
        assert "$46,850" in line, line
        print(f"ok: {len(line)} chars: {line}")


if __name__ == "__main__":
    test_entry()
    print("all tests passed")
