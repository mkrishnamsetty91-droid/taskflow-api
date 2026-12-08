---
name: taskflow-code-review
description: Review a TaskFlow diff or file for production issues (layering, errors, status codes, secrets, types, tests). Use when the learner asks for a review, before a pull request, or after finishing a day's code.
---

# TaskFlow code review

Review with this checklist. Report findings as: **severity**, **file and line**, **what is wrong**, **why it matters**, **how to fix it (hint only)**. Do not rewrite the code.

## Checklist
1. **Secrets:** no passwords, tokens, or connection strings with credentials in code, tests, or docs.
2. **Layering:** routers do not call SQL or Mongo directly; services do not know about HTTP.
3. **Status codes:** 201 on create, 200 on read or update, 204 on delete with no body, 404 when missing, 409 on conflict, 422 on validation.
4. **Errors:** no bare `except:`; database errors are mapped to HTTP responses; no stack traces leak to clients.
5. **Types:** type hints on public functions; `Optional` or `| None` where a value can be missing; Pydantic models for input and output.
6. **Data safety:** parameterized queries only (no string-built SQL); sessions closed or scoped; no shared mutable default arguments.
7. **Tests:** each new endpoint or rule has tests (happy path, 404, 422, 409 where relevant).
8. **Naming and size:** names say what they do; functions are short; no dead code.
9. **Commit hygiene:** the change is one logical unit; message uses `feat:`, `fix:`, `test:`, `docs:`, or `chore:`.

## Output format
- Start with a one-line summary: how many issues by severity.
- List the findings, most severe first.
- End with one question that makes the learner explain a decision.
