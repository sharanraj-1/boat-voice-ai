# Bolna platform facts (from official docs, read 2026-12-23)

Only what the docs say. Source pages under https://www.bolna.ai/docs/.

| Topic | Fact | Source page |
|---|---|---|
| API base + auth | `https://api.bolna.ai`, `Authorization: Bearer <key>` | api-reference/introduction |
| Agents | `GET /v2/agent/all`, `GET/PUT/PATCH/DELETE /v2/agent/{id}`, `POST /v2/agent` → `{agent_id, state, version_id}` | api-reference/agent/v2/overview, create |
| PATCH limits | Only name, welcome message, webhook, synthesizer, guardrails, summary, telephony provider and `agent_prompts`. Tools/LLM/transcriber need PUT | agent/v2/patch_update |
| Prompt | `agent_prompts.task_1.system_prompt` | agent/v2/create |
| Custom function | `name, description, parameters, pre_call_message, key: "custom_task", value{method, url, param (%(x)s), api_token, headers}`. Same shape as the PDF tool JSON | tool-calling/custom-function-schema |
| Failure message | **No field exists.** `pre_call_message` is spoken only while the call runs. Failure lines must live in the system prompt (resolves C3) | custom-function-schema, pre-call-webhooks |
| API wrapping | `tools_config.api_tools = {tools: [...], tools_params: {<name>: ...}}`. How `custom_task` items sit inside it is not documented; check against what the API returns after creation, else configure tools in Agent Studio | agent/v2/create |
| Transfer Call | tool `key: "transfer_call"`; number goes in `tools_params.<name>.param` as `{"call_transfer_number": "+91…", "call_sid": "%(call_sid)s"}` | tool-calling/transfer-calls |
| Call history | `GET /v2/agent/{id}/executions?from&to` (max 7-day window), `GET /executions/{id}` has `latency_data.time_to_first_audio` (unit not stated); per-turn latency in the execution debug bundle / raw logs | executions/* |
| Web call | No REST endpoint for a test link. Web Call SDK or dashboard widget (`pk_…` public key from Developers → Web widget) | developer-resources/sdks/web-call-api |
| Pricing | $0.04/min when STT, LLM and voice are all "Value" models; $0.06/min if any is "Standard"; includes platform and India telephony on Plivo/Vobiz. Own keys = usage-based | get-started/what-it-costs |
| Providers | LLM: openai, azure, anthropic, google, deepseek, sarvam, …; STT: deepgram, azure, sarvam, elevenlabs, assembly, …; TTS: elevenlabs, cartesia, sarvam, smallest, deepgram, polly, azuretts, … | agent/v2/create |

Not yet read: per-model price list (pricing/call-pricing), errors page, PUT page, web-widget page.
