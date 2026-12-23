# Problem statement and requirements traceability

Source: `docs/source/assignment-pdf.md` (PDF page numbers as `p.N`). MP = master prompt.

## Problem
boAt buyers whose earbuds, headphones, neckbands, speakers or smartwatches stopped working (no sound, no charge, no pairing, fast battery drain) call support. Every call repeats the same checks: who is calling, which order, is it in warranty, when can a courier collect it (p.2). Goal: one inbound call ends with **a replacement number and pickup slot**, or **a ticket number and callback time** (p.3).

**Caller goal:** a working product, fast. **Agent goal:** verify, check warranty, book pickup and free replacement. **Buyer:** boAt head of customer support (p.33).

Sandbox "today" is Wed 23 Dec 2026 (p.5).

## Requirements traceability matrix
Status: NOT STARTED · IN PROGRESS · DONE (with evidence) · BLOCKED

| ID | Requirement | Source | Owner | Verified by | Status |
|---|---|---|---|---|---|
| R01 | Verify phone + pincode via verify_customer before sharing any order detail | p.3, p.8 | 04 | Test 1, 2 | NOT STARTED |
| R02 | `verified: false` → ask pincode again, share nothing | p.4, p.9 | 04/05 | Test 2 | NOT STARTED |
| R03 | 404 CUSTOMER_NOT_FOUND → ask caller to check number, invent nothing | p.9 | 04 | Test 3 | NOT STARTED |
| R04 | Map caller words to one of 6 issue values; 422 → remap | p.12–13 | 02 | Test 1, 5 | NOT STARTED |
| R05 | Offer replacement only on `eligible: true`; else read reason, no booking, offer ticket | p.4, p.13 | 04 | Test 4, 5 | NOT STARTED |
| R06 | Order status: in_transit → expected date; cancelled → say so | p.11 | 04 | Test 6 | NOT STARTED |
| R07 | 409 REPLACEMENT_EXISTS → read existing RPL + pickup, book nothing | p.4, p.13, p.17 | 03/04 | Test 7 | NOT STARTED |
| R08 | `serviceable: false` / PICKUP_NOT_AVAILABLE → offer ticket, no booking | p.15, p.17 | 04 | Test 8 | NOT STARTED |
| R09 | Offer only API slots; SLOT_NOT_AVAILABLE → re-offer listed slots | p.15, p.17 | 04 | Test 9 | NOT STARTED |
| R10 | Book only after read-back + clear yes to date and slot | p.3, p.16 | 04 | Test 1, 10 | NOT STARTED |
| R11 | Read IDs one character at a time | p.3 | 05 | Test 1, 7, 11 | NOT STARTED |
| R12 | DOA / wrong item / refund / angry / "human" → raise_ticket (right reason), read TKT, Transfer Call | p.3, p.18–19 | 09/06 | Test 11 | NOT STARTED |
| R13 | Confirm ticket summary with caller before raise_ticket | p.18 | 05 | Test 11 | NOT STARTED |
| R14 | Slow API (~4.5 s): filler line, no repeat call | p.6, p.29 | 06/08 | Test 12 | NOT STARTED |
| R15 | 500 UPSTREAM_ERROR: sorry, retry once, then ticket/callback | p.9, p.29 | 03/04 | Test 13 | NOT STARTED |
| R16 | Never claim success the API did not return | MP rule 11 | 04 | Test 13 | NOT STARTED |
| R17 | Six custom functions, PDF JSON, each with pre-call filler | p.20–25, p.31 | 03/06 | Bolna config export | NOT STARTED |
| R18 | Failure message per tool | MP §2 | 03/06 | Bolna config | NOT STARTED, see C3 |
| R19 | Speak each API `message`; dates as "Thursday, 24 December" | p.30–31 | 04 | Test log | NOT STARTED |
| R20 | Transfer Call configured for human handoff | p.31 | 06 | Test 11 | NOT STARTED |
| R21 | External notification (Telegram/email) via Mesa Sandbox notification endpoint | MP §2 | 03 | — | BLOCKED, see C2 |
| R22 | Live web-call/phone link that opens in a private window | p.33, p.36 | 06 | Manual check | NOT STARTED |
| R23 | ≥10 test calls with pass/fail, latency median and worst; all 13 scenarios | p.27–29, p.34 | 07 | `tests/test-log.md` | NOT STARTED |
| R24 | 60-second recording of one full call | p.33–34 | 06 | `deliverables/recordings/` | NOT STARTED |
| R25 | Pitch deck 10 slides (max 12), p.34 order, every estimate sourced or "estimate" | p.33–34 | 10 | Deck | NOT STARTED |
| R26 | GitHub/Drive folder: prompt, tool JSON, test log | p.36 | 01 | Link check | NOT STARTED |
| R27 | Bolna API key (30-day) + Agent ID in submission sheet only | p.32, p.36 | 06/08 | Sheet | NOT STARTED |
| R28 | No secrets in repo/deck/screenshots | p.32, MP §11 | 08 | `git grep` | IN PROGRESS |

## Conflicts and gaps (also in `coordination/decisions.md`)
- **C1 Rubric.** MP §9 weights (25/15/15/10/10/10/10/5, business 5) differ from the grader's PDF p.35 (working agent 25, tool calls 20, conversation + edge cases 15, latency 10, **pitch 20**, proof/risks/pilot 10). Proposed: optimise for PDF p.35 since the grader uses it.
- **C2 Notification action.** MP requires a Telegram/email message through a "Mesa Sandbox notification endpoint". The PDF documents no such endpoint. Blocked until the user supplies the spec or the "additional submission checklist" MP mentions.
- **C3 Failure messages.** MP requires a failure message per tool; the PDF tool JSON has only `pre_call_message`. Need to check whether Bolna custom functions have a failure-message field. If not, failure lines go in the prompt.
- **C4 Missing reference.** MP cites an "additional submission checklist" that was not supplied.
- **C5 Key in tool JSON.** PDF p.31 says paste the tool JSON with the key unchanged. Repo copies use `<MESA_API_KEY>`; the literal key goes only into Bolna.
- **C6 Test count.** MP says ≥10 tests; PDF lists 13. Plan: run all 13.
