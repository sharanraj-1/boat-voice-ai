# Decisions log

| ID | Decision | Why | Status |
|---|---|---|---|
| D1 | No custom backend: Bolna custom functions call the Mesa API directly | PDF p.31 builds it this way. Saves a network hop and a server to host, secure and keep alive | PROPOSED, for Gate 1 |
| D2 | Tool JSON in the repo uses `<MESA_API_KEY>`; the literal key goes only into Bolna and `.env` | Resolves C5: PDF says paste the key unchanged, but no secrets in Git | ACCEPTED |
| D3 | Workspace changes from master prompt §5: `credentials-checklist.md` and `access-status.md` merged into `required-inputs.md`; architecture diagram lives inside `system-architecture.md`; deliverable files are created when they have content, not as empty placeholders | Fewer files to keep in sync; same information | ACCEPTED |
| D4 | Run all 13 PDF scenarios, not just 10 | The grader's test plan has 13 rows (C6) | ACCEPTED |
| D5 | Per-tool failure lines live in the system prompt, keyed by tool name | Bolna custom functions have no failure-message field (resolves C3) | ACCEPTED |
| D6 | Drive Bolna through its REST API with the key in `.env`; fall back to Agent Studio for anything the API does not document (custom_task wrapping, web-call link) | User supplied the key; the account has no agents yet | ACCEPTED |

## Open conflicts (need the user)
| ID | Conflict | Proposed default |
|---|---|---|
| C1 | Rubric weights: master prompt §9 vs PDF p.35 (pitch is 20 pts in the PDF, 5 in the master prompt) | Optimise for PDF p.35 |
| C2 | Notification endpoint: master prompt requires it; PDF has none | Blocked until spec supplied; do not invent |
| C4 | "Additional submission checklist" referenced but not supplied | Ask user |
