---
name: schema-erd-audit
description: Inspect generated Mermaid ER diagrams for missing foreign keys, orphan tables, and indexing risks.
---

# Schema ERD Audit

1. Verify every child table links to its parent entity via an explicit foreign key or documented key invariant.
2. Flag high-write tables missing composite indexes on query filters and timestamp columns.
3. Confirm monetary/status tables store immutable audit timestamps and explicit idempotency keys.

---
*Reference & setup guide: [Free Gemini Skills](https://www.freegeminiskills.top/tool/gemini-schema-erd-audit-skill)*
