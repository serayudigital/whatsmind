"""Shared helpers for WhatsMind tests. Standard library only."""
import json
import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run_tool(tool, text, *extra):
    """Run a tool on text via a temp file; return (code, stdout)."""
    with tempfile.NamedTemporaryFile("w", suffix=".txt",
                                     delete=False,
                                     encoding="utf-8") as f:
        f.write(text)
        path = f.name
    try:
        proc = subprocess.run(
            [sys.executable, os.path.join(REPO, "tools", tool), path,
             *extra],
            capture_output=True, text=True, timeout=60)
        return proc.returncode, proc.stdout
    finally:
        os.unlink(path)


def run_json(tool, text, *extra):
    code, out = run_tool(tool, text, *extra, "--json")
    return code, json.loads(out)


def read(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8") as f:
        return f.read()
