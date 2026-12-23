# Mesa sandbox API results

Run 2026-12-23 10:58 local · `python -I tests/api/run_scenarios.py`

| Scenario | Check | Call | Want | Got | Secs | Result | API message |
|---|---|---|---|---|---|---|---|
| 1 | verify Aditi | GET /d2c/customers | 200 | 200 | 0.31 | PASS | Thank you, Aditi. I can see 2 orders: the Airdopes 141 wireless earbuds, which was delivered on Wednesday, 10  |
| 1 | warranty 482301 no_sound | GET /d2c/warranty | 200 | 200 | 0.14 | PASS | Good news. Your Airdopes 141 is under warranty till Wednesday, 9 June 2027 and this issue is covered. I can ar |
| 1 | slots 560102 | GET /d2c/pickup-slots | 200 | 200 | 0.17 | PASS | We can pick up on Thursday, 24 December in the morning or afternoon or evening, Saturday, 26 December in the a |
| 2 | verify wrong pincode | GET /d2c/customers | 200 | 200 | 0.14 | PASS | The details do not match our record. Please say the delivery pincode again. |
| 3 | verify unknown phone | GET /d2c/customers | 404 | 404 | 0.15 | PASS | I could not find any order with this phone number. |
| 4 | warranty 482302 expired | GET /d2c/warranty | 200 | 200 | 0.16 | PASS | I am sorry, the warranty on your Stone 352 ended on Sunday, 1 November 2026, so it is not covered. |
| 5 | verify Rajesh | GET /d2c/customers | 200 | 200 | 0.18 | PASS | Thank you, Rajesh. I can see your order for the Rockerz 450 wireless headphones, which was delivered on Tuesda |
| 5 | warranty 482303 water | GET /d2c/warranty | 200 | 200 | 0.14 | PASS | I am sorry, water damage is not covered by the warranty. I can raise a ticket so a specialist calls you about  |
| 6 | order 482304 in transit | GET /d2c/orders | 200 | 200 | 0.19 | PASS | Your Wave Call 2 smartwatch, order B O A T 4 8 2 3 0 4, is on the way and should reach you by Saturday, 26 Dec |
| 6 | order 482307 cancelled | GET /d2c/orders | 200 | 200 | 0.14 | PASS | Your Stone 1200 Bluetooth speaker, order B O A T 4 8 2 3 0 7, was cancelled on Saturday, 5 December 2026. It c |
| 7 | warranty 482305 exists | GET /d2c/warranty | 409 | 409 | 0.15 | PASS | There is already a replacement, R P L 1 7 3 1, for this order. The pickup is on Thursday, 24 December in the m |
| 7 | book 482305 duplicate | POST /d2c/replacements | 409 | 409 | 0.13 | PASS | There is already a replacement, R P L 1 7 3 1, for this order. The pickup is on Thursday, 24 December in the m |
| 8 | warranty 482306 eligible | GET /d2c/warranty | 200 | 200 | 0.13 | PASS | Good news. Your Rockerz 255 Pro Plus is under warranty till Monday, 4 October 2027 and this issue is covered.  |
| 8 | slots 799001 none | GET /d2c/pickup-slots | 200 | 200 | 0.15 | PASS | Sorry, we do not offer doorstep pickup at pincode 7 9 9 0 0 1 yet. You can courier the product to our service  |
| 8 | book 482306 no pickup | POST /d2c/replacements | 409 | 409 | 0.15 | PASS | Sorry, we do not offer doorstep pickup at pincode 7 9 9 0 0 1 yet. I can raise a ticket so a specialist calls  |
| 9 | book unlisted slot | POST /d2c/replacements | 409 | 409 | 0.14 | PASS | That pickup time is not available. We can pick up on Thursday, 24 December in the morning or afternoon or even |
| 4 | book 482302 not eligible | POST /d2c/replacements | 409 | 409 | 0.17 | PASS | I am sorry, the warranty on your Stone 352 ended on Sunday, 1 November 2026, so it is not covered. |
| 11 | ticket angry | POST /d2c/tickets | 200 | 200 | 0.15 | PASS | I have raised ticket T K T 2 3 4 4. A specialist will call you within 4 hours. |
| 12 | verify slow | GET /d2c/customers | 200 | 200 | 4.73 | PASS | Thank you, Demo. I can see your order for the Airdopes 141 wireless earbuds, which was delivered on Wednesday, |
| 13 | verify server error | GET /d2c/customers | 500 | 500 | 0.15 | PASS | The order system is not responding right now. Please try again in a minute. |
| - | 422 bad issue | GET /d2c/warranty | 422 | 422 | 0.15 | PASS | The field 'issue' is not one of: no_sound, not_charging, bluetooth_pairing, battery_drain, physical_damage, wa |
| - | 401 wrong key | GET /d2c/customers | 401 | 401 | 0.17 | PASS | UNAUTHORIZED |

**22/22 passed.** Scenario 10 (no clear yes) is conversation-only. Happy-path booking is tested on the live agent.
