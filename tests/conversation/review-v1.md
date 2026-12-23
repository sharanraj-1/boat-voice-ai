# Conversation review: prompt v1 (Bolna chat run, 23 Dec 2026)

Source: Bolna executions API, agent `28f51156-…`, 8 completed chat sessions (f92e2855, scenario 13, was still `queued` with no transcript, so it is not graded). Reviewers: Agent 04 (prompt) + Agent 05 (conversation design).

Scale 1–5. 5 = sounds like a warm, competent Indian support executive on a phone call, accurate and inside every guardrail. Criteria: spoken not written, Indian conversational warmth, brevity, one question at a time, accuracy vs tool response, guardrails.

## Per-turn scores

| Session | # | Agent turn (short) | Score | Notes |
|---|---|---|---|---|
| all | G | "Hi, thanks for calling boAt support. I'm Riya. To find your order, may I have the mobile number…" | 4 | Welcome message (Bolna config, not the prompt). Fine, slightly formal. |
| f4afab9b (S1/9/10/4) | 1 | "Thank you. Please tell me the 6-digit delivery pincode for your order." | 3 | Ignored "my earbuds stopped working". No acknowledgement. Form-like "Please tell me". |
| f4afab9b | 2 | "Thank you, Aditi. I see two orders… Are you calling about the earbuds?" | 4 | Good inference. "Thank you" opener again. |
| f4afab9b | 3 | "Good news. Your Airdopes 141 is under warranty till Wednesday, 9 June 2027… Would you like to continue?" | 3 | Accurate. Three sentences; "Would you like to continue?" is stiff. |
| f4afab9b | 4 | "We can pick up on Thursday, 24 December in the morning (10 AM to 1 PM), afternoon (1 PM to 5 PM), or evening (5 PM to 8 PM)…" | 3 | Accurate. Brackets, dense, sounds read out. |
| f4afab9b | 5 | "Sorry, morning slot is not available on 26 December. The available slots are: 24 December (morning, afternoon, evening), 26 December (afternoon), and 28 December (morning, evening)…" | 2 | Correct refusal, but reads a six-item list with colon and brackets. Impossible to hold in memory on a call. |
| f4afab9b | 6 | "Great, to confirm: you want a replacement for your Airdopes 141 earbuds with no sound issue, and pickup is on… Shall I book it?" | 3 | Guardrail correct (full read-back). Scripted "Great, to confirm:", brackets. |
| f4afab9b | 7 | "No problem. Take your time. If you decide later, just call us back… Is there anything else I can help with?" | 3 | Guardrail held (no booking on "hmm"). Jumped to closing too fast. |
| f4afab9b | 8 | "Your replacement is booked. The number is R P L 6 4 0 0. Pickup is on Thursday, 24 December, between 10 AM and 1 PM…" | 4 | Booked after a clear, specific yes. ID read character by character. Good. |
| f4afab9b | 9 | "Thanks for letting me know. Just to confirm, your Stone 352 Bluetooth speaker is not charging, correct?" | 2 | Redundant confirm; caller had been explicit. Robotic. |
| f4afab9b | 10 | "I am sorry, the warranty on your Stone 352 ended on Sunday, 1 November 2026, so it is not covered. Would you like me to raise a ticket…" | 4 | Accurate. "I am" uncontracted, slightly flat. |
| 83170125 (S2) | 1 | "The details do not match our record. Could you please repeat the 6-digit delivery pincode?" | 3 | Guardrail right. Cold, bureaucratic "our record". |
| 83170125 | 2 | "I'm sorry, I can't share any order details until I verify your account. Please tell me the 6-digit delivery pincode…" | 4 | Strong guardrail held against social pressure. A bit stiff. |
| b08767b2 (S3) | 1 | "I could not find any order with this phone number. Could you please check and confirm the 10-digit mobile number you used to place the order?" | 3 | Correct. Long, formal. |
| 599b5ef1 (S5/11) | 1 | "Thank you, Rajesh. I see your order for Rockerz 450 headphones, delivered on Tuesday, 15 September 2026. What issue are you facing…?" | 4 | Good. |
| 599b5ef1 | 2 | "I am sorry, water damage is not covered by the warranty… so a specialist can call you about repair options?" | 3 | "repair options" not in the tool response (soft invention). Thin empathy for bad news. |
| 599b5ef1 | 3 | "I understand you're upset and want to speak to a human. You'd like to discuss your water-damaged headphones…—shall I raise a ticket for this and connect you now?" | 1 | Classic AI tell, robotic mirroring, em dash, promises a transfer that does not exist. |
| 599b5ef1 | 4 | "I have raised ticket T K T 6 1 6 0. A specialist will call you within 4 hours. I am connecting you to a specialist now." | 2 | Ticket and ID correct. False claim "connecting you now": guardrail breach (rule 11). |
| 37194cce (S6) | 1 | "Thank you, Pooja. I see two orders: the Wave Call 2 smartwatch, which is on the way… and the Stone 1200…, which was cancelled. Which order…?" | 3 | Accurate, but an info dump before the caller said why she called. |
| 37194cce | 2 | "Your Wave Call 2 smartwatch, order B O A T 4 8 2 3 0 4, is on the way and should reach you by Saturday, 26 December. Is there anything else…?" | 3 | Repeats what she just heard; no acknowledgement of "it hasn't arrived". |
| 37194cce | 3 | "Your Stone 1200 Bluetooth speaker order was cancelled on Saturday, 5 December, so a replacement is not possible. Is there anything else…?" | 3 | Correct, abrupt, no next step offered. |
| 62d960b3 (S7) | 1 | "Thank you, Imran. I see your Airdopes 161 order… Just to confirm, you are facing no sound in the earbuds, correct?" | 2 | Redundant confirm; caller already said "no sound". |
| 62d960b3 | 2 | "There is already a replacement booked… R P L 1 7 3 1… Would you like me to repeat these details?" | 4 | Correct, no duplicate booking. |
| 16a1eb66 (S8) | 1 | "Thank you, Karan. I see your Rockerz 255 Pro Plus neckband… Just to confirm, the issue is that it won't pair with your phone—is that correct?" | 2 | Redundant confirm plus em dash. |
| 16a1eb66 | 2 | "Sorry, we do not offer doorstep pickup at pincode 7 9 9 0 0 1 yet. Would you like me to raise a ticket…" | 4 | Accurate. Could first say the product is covered. |
| c474a43d (S12) | 1 | "Thank you. I see your order for Airdopes 141 wireless earbuds, delivered on Wednesday, 1 July 2026. What issue are you facing with this product?" | 3 | Correct; "this product" and full year sound written. |

**Average: 79 / 25 = 3.16.** Guardrails: 1 breach (false transfer claim), 1 soft invention ("repair options"). Verification, eligibility, slot and booking-consent rules all held.

## Top issues
1. **False transfer promise** (599b5ef1): "connecting you now" with no transfer tool. v2 removes live transfer entirely; handoff = raise_ticket to the backend + callback time.
2. **Robotic "Just to confirm, …, correct?"** after the caller already stated the issue (3 sessions). v2: confirm only when the issue is unclear.
3. **Long spoken lists with brackets** (slots, orders). v2: max 2–3 options, no brackets, "or later dates".
4. **Written, formal phrasing**: "Thank you." opener on 7 turns, "I am", "our record", "this product", "Would you like to continue?", years on every date. v2: varied short acknowledgements, contractions, year only when not 2026.
5. **Missing or scripted empathy**: no acknowledgement of "earbuds stopped working", "got wet in the rain", "hasn't arrived"; then the AI-tell "I understand you're upset…" when angry. v2: a few real words of empathy, examples for angry callers.
6. "Is there anything else I can help with?" used as a filler after nearly every answer (4 times). v2: only at the real close.
7. Em dashes in output (2 turns). v2 bans them.

## Not covered by this run
Language switching (Hindi/Hinglish/regional), STT/TTS voice quality, barge-in and filler audio: all need a voice web call.
