# Required inputs, credentials and access

Single tracker; it also covers the credentials checklist and access status. Values are never written here, only whether something is configured.
Status: RECEIVED · VERIFIED · MISSING · BLOCKED · NOT REQUIRED

## Already supplied by the PDF (do not ask the user)
| Input | Needed by | Status | Note |
|---|---|---|---|
| Mesa base URL | 03, 06 | RECEIVED | p.5 |
| Mesa API key (class key) | 03, 06, 07 | RECEIVED | In `.env` (git-ignored). Not VERIFIED until the first sandbox call after Gate 2 approval |
| Endpoint params, responses, error codes | 03, 04, 07 | RECEIVED | p.6–19 |
| Bolna tool JSON with filler lines | 03, 06 | RECEIVED | p.20–25 |
| Test records and 13-row test plan | 07 | RECEIVED | p.26–29 |
| Prompt skeleton | 04 | RECEIVED | p.30 |
| Pitch framework and grading | 10 | RECEIVED | p.33–35 |
| Escalation reasons and priorities | 09 | RECEIVED | p.19 (P1: DOA, angry; else P2) |

## Not required
| Input | Why |
|---|---|
| Own server / hosting / deployment infra | Bolna hosts the agent and calls Mesa directly (decision D1) |
| SIP trunk / phone number | PDF accepts a web-call link (p.36) |
| Separate STT/TTS provider accounts | Use what the Bolna plan includes |

## Missing — prioritised
| P | ID | Input | Needed by | Status |
|---|---|---|---|---|
| P0 | Q1 | How we access Bolna | 01, 06 | VERIFIED 2026-12-23: Bolna API key in `.env`; `GET /v2/agent/all` → 200, 0 agents. We create a new agent |
| P0 | Q2 | Submission cutoff time today | 01, all | MISSING |
| P0 | Q3 | Transfer Call destination number | 06, 09 | MISSING |
| P1 | Q4 | Notification endpoint spec (URL, auth, schema, channel) or the "additional submission checklist" | 03 | BLOCKED (C2, C4) |
| P1 | Q5 | Which rubric to optimise: PDF p.35 or master prompt §9 | 01, 10 | MISSING (default: PDF) |
| P1 | Q6 | Approval to call the sandbox, including creating replacements/tickets during tests | 03, 07 | MISSING (asked at Gate 2) |
| P1 | Q7 | Language (English / Hinglish), agent name, voice personality | 02, 04, 05 | MISSING (default: English, warm, short) |
| P1 | Q8 | LLM, STT and TTS options available in the user's Bolna plan | 02, 04, 06 | RECEIVED from Bolna docs (see `docs/bolna-platform-notes.md`); final pick at Gate 1 |
| P2 | Q9 | Human cost per call, monthly call volume, average handling time, or OK to research and cite | 10 | MISSING |
| P2 | Q10 | Deck format (Google Slides / PPTX); name, section, roll number | 10 | MISSING |
| P2 | Q11 | Repo host: GitHub (grader needs view access) or Drive folder | 01 | MISSING |
| — | Q12 | Bolna API key (30-day) | 06 | VERIFIED, in `.env`. It was pasted in chat, so make a fresh 30-day key for the submission sheet and delete this one after grading |
| — | Q13 | Bolna Agent ID | 06 | MISSING until we create the agent (after Gate 1) |
