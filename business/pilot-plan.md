# 4-week pilot plan

Buyer: boAt head of customer support. Case study, mock API and data. Figures are estimates unless a source is given (see `cost-model.md`).

## Scope
- Inbound warranty calls only (product stopped working: no sound, no charge, no pairing, battery drain).
- The agent verifies phone + pincode, checks warranty, books a free replacement pickup, or raises a ticket in the Mesa backend so a specialist calls back (no live transfer).
- Out of scope, always routed to a human with a ticket: damaged on arrival, wrong item, refund, angry caller, "give me a human".

## The one decisive metric
**Automated resolution rate (ARR)** of eligible warranty calls = calls where the agent completed a correct outcome with no human (replacement booked after a clear yes, or a correct "not eligible / already booked" answer) ÷ all warranty calls the agent answered.

Guardrail metric (pass/fail, not traded off): **zero wrong actions**. A wrong action is a booking made without read-back and a clear yes, a booking on an ineligible order, or any order detail shared before verification. Checked on 100% of bookings and a 10% sample of other calls.

## Go / no-go rule (end of week 4)
| Result | Decision |
|---|---|
| ARR ≥ 60% **and** zero wrong actions | **Go**: expand to 100% of warranty calls |
| ARR 26–59% and zero wrong actions | Extend 4 weeks, fix the top 3 failure reasons |
| ARR < 26% (below break-even, 16.56 / 65, see cost model) **or** any wrong action | **No-go**: stop and review |

## Timeline
| Week | Traffic | Work |
|---|---|---|
| 1 | 10% of warranty calls | Shadow review of every call; fix prompt and tool errors daily |
| 2 | 25% | Measure ARR, median and worst response latency, handoff (ticket) reasons |
| 3 | 50% | Tune filler lines and edge cases; weekly review with support lead |
| 4 | 50% | Freeze changes; final ARR, CSAT sample, cost per call from Bolna billing |

## Other numbers we report (not decisive)
- Median and worst agent response latency (from Bolna call logs).
- Cost per AI call from Bolna billing vs ₹16.56 estimate.
- Handoff (ticket) rate and top handoff reasons.
- Caller satisfaction: 1-question post-call SMS (estimate of response rate unknown).

## The ask
1. Route **10% of inbound warranty calls** (rising to 50%) to the agent for 4 weeks.
2. Read access to an order and warranty API (sandbox first), and a slot API for courier pickups.
3. One support team lead for 2 hours a week for call reviews.
4. Agreement on the go/no-go rule above before day 1.
