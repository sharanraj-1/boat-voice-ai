# Cost model: AI call vs human call (boAt warranty replacement)

Owner: Agent 10 (product-strategy-lead). Case study: mock API and mock data. **None of these figures is boAt's real data.** Every number has a source URL or the word "estimate".

## 1. Inputs

| # | Input | Value used | Source |
|---|---|---|---|
| I1 | Bolna price, all Value models (STT+LLM+TTS) | $0.04 / min, includes India telephony on Bolna's Plivo/Vobiz numbers and platform fee | https://www.bolna.ai/docs/get-started/what-it-costs.md |
| I2 | Bolna price, any Standard model | $0.06 / min (same inclusions) | https://www.bolna.ai/docs/get-started/what-it-costs.md |
| I3 | USD to INR | ₹92 / $ (near 92.15 on 17 Dec 2026) | https://www.investingcube.com/cryptocurrency/usd-inr-forecast-rupee-pulls-back-from-96-78-peak-to-92-15/ |
| I4 | AI call length | 3.0 min | **estimate** (replace with the median from Bolna call history once tests run) |
| I5 | Human cost per connect, BPO, fully loaded | ₹55–75 (₹65 midpoint used) | https://caller.digital/blog/ai-voice-agent-vs-human-india-cost-roi |
| I6 | Human cost per connect, in-house | ₹85–130 | https://caller.digital/blog/ai-voice-agent-vs-human-india-cost-roi |
| I7 | Fully loaded BPO agent cost | ₹30,000–45,000 / month | https://caller.digital/blog/ai-voice-agent-vs-human-india-cost-roi |
| I8 | Cross-sector human AHT | ~6 min 10 s (Sprinklr data, 2026) | https://kayako.com/blog/average-handle-time-industry-standard/ |
| I9 | BPO voice agent base pay (cross-check) | ~₹15,500 / month average (₹185,806 / yr) | https://payscale.com/research/IN/Job=Call_Center_Agent/Salary/e8cc28f3/Customer-Service |
| V | Warranty calls per month | 10,000 | **estimate** (scenario only; boAt's real volume is not public) |
| r | Share of calls the agent fully resolves (booked replacement or correct "not eligible" answer, no human) | 60% | **estimate** (the pilot measures the real value) |
| S | One-time setup: build, QA, pilot operations | ₹3,00,000 | **estimate** |

Choice of base case: the stack uses Sarvam saaras:v4 (STT), OpenAI gpt-4.1 (LLM), ElevenLabs eleven_v4_turbo + Sarvam bulbul:v3 (TTS). Each model's Value/Standard tier is only in the Bolna dashboard and is not yet checked. We assume at least one model is Standard, so the base case is **$0.06/min** (the more expensive tier). The Value case is shown as the upside.

## 2. Cost per call

AI cost per call `A = price_per_min × minutes × FX`

| Case | Formula | A (₹ / call) |
|---|---|---|
| Base: Standard tier | 0.06 × 3.0 × 92 | **₹16.56** |
| Upside: Value tier | 0.04 × 3.0 × 92 | ₹11.04 |

Human cost per call `H` = ₹65 (BPO loaded midpoint, I5). Range ₹55–130 (I5–I6).

Cross-check from first principles (estimate): an agent works 22 days × 8 h = 176 h. At 75% occupancy (estimate) that is 7,920 talk minutes; at 6.2 min AHT (I8) that is about 1,277 calls. ₹30,000–45,000 (I7) / 1,277 = **₹23–35 per call**, labour only, with no supervision, QA, telephony, seat or attrition costs. The cited ₹55–75 includes those overheads, so ₹65 is used; the ₹23–35 floor is the pessimistic case below.

**AI is 3.9× cheaper per call in the base case** (65 / 16.56).

## 3. Monthly saving

Today: every call goes to a human. `Cost_today = V × H`

With the agent: every call starts with the AI; the unresolved share (1 − r) is handed to a human specialist through a ticket and callback (no live transfer). `Cost_AI = V × A + V × (1 − r) × H`

`Saving = Cost_today − Cost_AI = V × (r × H − A)`

| Scenario | H | A | r | Saving / month |
|---|---|---|---|---|
| **Base** | ₹65 | ₹16.56 | 60% | 10,000 × (39.00 − 16.56) = **₹2,24,400** |
| Value tier | ₹65 | ₹11.04 | 60% | 10,000 × (39.00 − 11.04) = ₹2,79,600 |
| Low resolution | ₹65 | ₹16.56 | 40% | 10,000 × (26.00 − 16.56) = ₹94,400 |
| Pessimistic human cost | ₹30 | ₹16.56 | 60% | 10,000 × (18.00 − 16.56) = ₹14,400 |
| In-house team | ₹107.5 | ₹16.56 | 60% | 10,000 × (64.50 − 16.56) = ₹4,79,400 |

Annual saving, base case: ₹2,24,400 × 12 = **₹26.9 lakh** (estimate).

## 4. Break-even and payback

Break-even resolution rate: saving > 0 when `r > A / H` = 16.56 / 65 = **25.5%**. If the agent resolves fewer than about 1 in 4 calls, it costs more than it saves. This is the floor for the pilot's go/no-go rule (see `pilot-plan.md`).

Payback: `S / monthly saving` = 3,00,000 / 2,24,400 = **1.3 months** (base case, estimate). Low-resolution case: 3.2 months.

## 5. What is not modelled (state this if asked)
- Human time saved on the handed-off 40%: the ticket is already raised and the caller already verified, so those human calls should be shorter. Not counted (conservative).
- Courier pickup and replacement product cost: the same with or without the agent, so it cancels out.
- After-hours coverage: the agent answers 24×7; the value of fewer abandoned calls is not counted.
- Bolna plan fees beyond per-minute pricing, if any, and the cost of any own-carrier SIP trunk (billed by the carrier per I1/I2).

## 6. Replace before final submission
- I4 with the measured median call length from Bolna call history.
- V, r with numbers the buyer gives us, or keep them labelled "estimate".
