---
name: arch-diagram-brief
description: Generate a concise one-page architecture brief with Mermaid flowchart and ER diagrams straight from source code.
---

# Architecture Diagram Brief

1. Run `python3 scripts/repo_to_mermaid.py <repo>` to extract real module dependencies and SQL relationships.
2. Pair the diagram with a 5-line summary of entry points, stateful stores, and external APIs.
3. Highlight coupling hotspots and any circular dependency risks observed in the graph.

---
*Reference & setup guide: [Free Gemini Skills](https://www.freegeminiskills.top/tool/gemini-repo-diagram-mapper)*
