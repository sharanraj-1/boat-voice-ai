# boAt — Inbound Warranty Replacement Voice Agent

Mesa School Voice AI final build (23 Dec 2026). A Bolna voice agent ("Riya") that verifies the caller, checks warranty on the Mesa Sandbox API and books a free replacement pickup, or raises a ticket and hands off to a human.

> Case study. Mock API and mock data. Not affiliated with or endorsed by boAt.

## Live agent
- Bolna Agent ID: `28f51156-9096-4478-8be9-8f56e7676262`
- Stack: Bolna (hosting, telephony) · Deepgram nova-3 STT · OpenAI gpt-4.1 · ElevenLabs eleven_v4_turbo TTS · six Bolna custom functions → Mesa Sandbox API (no custom backend)

## Architecture
```mermaid
flowchart LR
  C[Caller] -->|voice| B[Bolna agent]
  B --> STT[Deepgram STT] --> LLM[gpt-4.1 + system prompt]
  LLM --> TTS[ElevenLabs TTS] --> C
  LLM -->|custom functions, Bearer key| M[(Mesa Sandbox API /v1/d2c)]
  M --> V[verify_customer] & O[get_order_status] & W[check_warranty] & S[get_pickup_slots] & R[book_replacement] & T[raise_ticket]
  LLM -->|after raise_ticket| X[Transfer Call → human]
```
Order: verify_customer → check_warranty → get_pickup_slots → (read-back + clear yes) → book_replacement. raise_ticket before any transfer. Each tool's pre_call_message covers API wait (slow record ~4.7 s). Failure lines live in the prompt (Bolna has no per-tool failure field).

## Files
| Item | Where |
|---|---|
| System prompt | `prompts/master-system-prompt.md` |
| Tool JSON (6 Mesa tools, key as `<MESA_API_KEY>`) | `integrations/*.json` |
| Deploy script (creates/updates the Bolna agent) | `deployment/deploy_bolna.py` |
| API scenario tests (22/22 pass) | `tests/api/run_scenarios.py`, `tests/api/results.md` |
| Test log: 13 scenarios on the live agent (12 pass, 1 partial) + latency | `tests/test-log.md` |
| Business case and pilot | `business/cost-model.md`, `business/pilot-plan.md` |
| Pitch deck | `deliverables/pitch-deck/README.md` |
| Requirements traceability | `docs/problem-statement.md` |

## Setup
Copy `.env.example` to `.env`, set `MESA_API_KEY`, `BOLNA_API_KEY` (and `TRANSFER_NUMBER` for handoff), then `python -I deployment/deploy_bolna.py`. Keys are never committed.

## Known gaps
- Transfer Call destination not configured yet (scenario 11 partial).
- Tests ran in Bolna's text chat; voice web-call latency (STT/TTS) and the 60-second recording are still to do.
- Notification (Telegram/email) action not built: no notification endpoint exists in the assignment PDF.
