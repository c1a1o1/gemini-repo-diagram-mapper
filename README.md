# Gemini Repo Diagram Mapper

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)

A **Gemini CLI extension** that turns any codebase and SQL schema into clean **Mermaid `flowchart LR` + `erDiagram`** architecture maps using a zero-dependency Python scanner (`scripts/repo_to_mermaid.py`), saving massive context tokens on onboarding and reviews.

> Curated alongside the [Free Gemini Skills Directory](https://www.freegeminiskills.top) — explore verified Gemini CLI extensions, long-context tools, and Mermaid/diagram skills.

## Quick Install

```bash
gemini extensions install https://github.com/c1a1o1/gemini-repo-diagram-mapper
```

Or run locally:

```bash
python3 scripts/repo_to_mermaid.py tests/sample_project
python3 scripts/validate.py
```
