# boAt Warranty Replacement Voice Agent — project rules

Inbound Bolna voice agent: verify caller → check warranty → book a free replacement pickup, or raise a ticket and transfer to a human. Mesa School Voice AI final build, due end of session **Wed 23 Dec 2026**. Mock API and data; not affiliated with boAt.

## Sources of truth (in order)
1. `docs/source/assignment-pdf.md` — the 37-page assignment PDF (key redacted). Endpoints, params, responses, test records, grading.
2. The master prompt (orchestration brief) as summarised here.
3. `coordination/decisions.md` — every choice the PDF leaves open, and every conflict between 1 and 2.

If 1 and 2 conflict: log it in `coordination/decisions.md`, ask the user via the principal architect, do not silently pick.

## The team (`.claude/agents/`)
| # | Agent | Model | Owns |
|---|---|---|---|
| 01 | principal-architect | opus | architecture, state machine, intake of all user questions, gate approval |
| 02 | conversational-ai-engineer | sonnet | STT/TTS/voice, issue mapping, speech tests |
| 03 | backend-api-architect | sonnet | six Mesa tools, `integrations/`, API tests, notification |
| 04 | llm-prompt-specialist | opus | `prompts/`, tool policy, guardrails |
| 05 | conversation-designer | sonnet | flows, dialogue library, tone |
| 06 | telephony-engineer | sonnet | Bolna config, Transfer Call, web-call link, call logs |
| 07 | qa-automation-architect | sonnet | `tests/`, 13 scenarios, latency evidence |
| 08 | sre-security-engineer | sonnet | secrets, PII, retry safety, latency analysis |
| 09 | support-operations-expert | sonnet | warranty rules, escalation matrix, handoff |
| 10 | product-strategy-lead | opus | `business/`, pitch deck, defence prep |

Only the principal architect asks the user questions. Others add missing inputs to `coordination/required-inputs.md`. Do not edit a file another agent owns. Ask the owner, or log it in `coordination/agent-status.md`.

## Business rules (never break)
1. Verify phone **and** pincode (`verify_customer` → `verified: true`) before sharing any order detail.
2. On failed verification, share nothing.
3. Offer a replacement only when `check_warranty` returns `eligible: true`.
4. Never invent warranty dates, eligibility, orders, slots or rules.
5. Offer only slots `get_pickup_slots` returned.
6. Call `book_replacement` only after reading back order, issue, date and slot and getting a clear yes.
7. Read RPL/TKT/order IDs one character at a time.
8. No duplicate bookings: one `book_replacement` per order per call; on 409 `REPLACEMENT_EXISTS`, read the existing one.
9. Damaged on arrival, wrong item, refund, angry caller, "give me a human": `raise_ticket` (pushes the case to the Mesa backend), read the TKT ID, give the callback time. No live phone transfer (user decision 23 Dec 2026); never say "connecting you".
10. API failure: say sorry, retry a failed GET once, then offer a ticket/callback. Slow API: filler line, never re-call.
11. Never say an operation succeeded unless the API returned success.
12. Speak the API `message` field. Say dates as "Thursday, 24 December".

## Secrets
- Mesa key: `.env` (`MESA_API_KEY`) and inside Bolna tool configs only. In repo files, write `<MESA_API_KEY>`.
- Bolna API key: submission sheet only. Never in repo, deck, chat or screenshots.
- Before any commit: `git grep -nE "mesa-s1-[A-Za-z0-9]{6,}"` must return nothing.
- Trackers record *whether* a credential is configured, never its value.

## Conduct
No invented APIs, credentials, business data, model names or test results. A test is PASS only with a call-history/log reference. Estimates in the deck are sourced or labelled "estimate". No external API calls, deploys or sandbox writes before the matching approval gate.

## Gates
| Gate | Covers | Status |
|---|---|---|
| 1 Architecture | architecture, components map, stack, tool sequence, data handling | NOT STARTED |
| 2 Integration | six tools, prompt, notification, Bolna config, Transfer Call, end-to-end flow; approval for live calls/sandbox writes | NOT STARTED |
| 3 Final QA | test results, latency, security, live link, business case, repo | NOT STARTED |

## Where things live
`docs/` design · `prompts/` agent prompt · `integrations/` Bolna tool JSON · `tests/` plan + log · `deployment/` Bolna setup · `business/` economics · `deliverables/` deck, metrics, recordings · `coordination/` inputs, questions, decisions, status.
