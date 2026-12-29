#!/usr/bin/env python3
"""Zero-dependency codebase & SQL schema to Mermaid (flowchart LR + erDiagram) generator."""
import argparse
import os
import re

SKIP_DIRS = {".git", "node_modules", "vendor", "__pycache__", ".venv", "dist", "build"}
PY_IMP_RE = re.compile(r"^(?:from\s+([\w\.]+)\s+import|import\s+([\w\.]+))", re.M)
JS_IMP_RE = re.compile(r"(?:from\s+|require\()[\"']([^\"']+)[\"']", re.M)
SQL_TBL_RE = re.compile(r"CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?[`\"]?(\w+)[`\"]?\s*\((.*?)\)\s*;", re.I | re.S)
SQL_FK_RE = re.compile(r"FOREIGN\s+KEY\s*\([^)]+\)\s*REFERENCES\s+[`\"]?(\w+)[`\"]?", re.I)


def scan_repo(root):
    edges = set()
    tables = {}
    fks = set()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            rel = os.path.relpath(fp, root).replace("\\", "/")
            node = re.sub(r"[^A-Za-z0-9_]", "_", rel)
            with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                txt = f.read()
            if fn.endswith(".py"):
                for m in PY_IMP_RE.finditer(txt):
                    tgt = (m.group(1) or m.group(2)).split(".")[0]
                    tnode = re.sub(r"[^A-Za-z0-9_]", "_", tgt)
                    if tnode and tnode != node:
                        edges.add((rel, tgt, node, tnode))
            elif fn.endswith((".js", ".ts", ".mjs")):
                for m in JS_IMP_RE.finditer(txt):
                    tgt = m.group(1)
                    if tgt.startswith("."):
                        tnode = re.sub(r"[^A-Za-z0-9_]", "_", tgt)
                        edges.add((rel, tgt, node, tnode))
            elif fn.endswith(".sql"):
                for m in SQL_TBL_RE.finditer(txt):
                    tname = m.group(1)
                    body = m.group(2)
                    cols = []
                    for ln in body.splitlines():
                        ln = ln.strip().rstrip(",")
                        if not ln or re.match(r"^(?:PRIMARY|UNIQUE|KEY|INDEX|CONSTRAINT|FOREIGN)\b", ln, re.I):
                            continue
                        cm = re.match(r"^[`\"]?(\w+)[`\"]?\s+(\w+)", ln)
                        if cm:
                            cols.append((cm.group(2), cm.group(1)))
                    tables[tname] = cols[:8]
                    for fm in SQL_FK_RE.finditer(body):
                        fks.add((tname, fm.group(1)))
    return sorted(edges), tables, sorted(fks)


def to_mermaid(edges, tables, fks):
    parts = ["```mermaid", "flowchart LR"]
    if edges:
        for src_lbl, dst_lbl, sn, dn in edges[:40]:
            parts.append(f'  {sn}["{src_lbl}"] --> {dn}["{dst_lbl}"]')
    else:
        parts.append('  empty["No local imports found"]')
    parts.append("```")
    if tables:
        parts.extend(["", "```mermaid", "erDiagram"])
        for tname, cols in sorted(tables.items()):
            parts.append(f"  {tname} {{")
            for ctype, cname in cols:
                parts.append(f"    {ctype} {cname}")
            parts.append("  }")
        for child, parent in fks:
            parts.append(f"  {parent} ||--o{{ {child} : references")
        parts.append("```")
    return "\n".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?", default=".")
    args = ap.parse_args()
    edges, tables, fks = scan_repo(args.path)
    print(to_mermaid(edges, tables, fks))


if __name__ == "__main__":
    main()
