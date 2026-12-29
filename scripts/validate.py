#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ext = json.load(open(os.path.join(ROOT, "gemini-extension.json"), encoding="utf-8"))
    assert ext["name"] == "gemini-repo-diagram-mapper"
    for s in [".gemini/skills/arch-diagram-brief/SKILL.md", ".gemini/skills/schema-erd-audit/SKILL.md"]:
        assert re.match(r"^---\n.*?name:.*?description:.*?\n---\n", open(os.path.join(ROOT, s), encoding="utf-8").read(), re.S)

    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/repo_to_mermaid.py"), os.path.join(ROOT, "tests/sample_project")], text=True, capture_output=True)
    assert r.returncode == 0, r.stderr
    assert "flowchart LR" in r.stdout and "handle_order" not in r.stdout and "service" in r.stdout
    assert "erDiagram" in r.stdout and "users ||--o{ orders : references" in r.stdout, r.stdout
    print("gemini-repo-diagram-mapper: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
