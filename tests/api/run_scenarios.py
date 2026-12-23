"""Runs the PDF's 13 test scenarios against the Mesa sandbox at API level and asserts each expected result.
Usage: python -I tests/api/run_scenarios.py   (reads MESA_BASE_URL / MESA_API_KEY from .env)
shortcut: happy-path book_replacement is NOT called here, so the live voice demo can still create RPL for BOAT-482301."""
import json, time, urllib.request, urllib.error, pathlib, datetime

root = pathlib.Path(__file__).resolve().parents[2]
env = dict(l.split("=", 1) for l in (root / ".env").read_text(encoding="utf-8-sig").splitlines() if "=" in l and not l.startswith("#"))
BASE, KEY = env["MESA_BASE_URL"].strip(), env["MESA_API_KEY"].strip()

def call(method, path, params=None, body=None, key=KEY):
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    t = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            code, data = r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        code, data = e.code, json.loads(e.read() or b"{}")
    return code, data, round(time.perf_counter() - t, 2)

import urllib.parse
G = lambda p, **q: ("GET", p, q, None)
P = lambda p, **b: ("POST", p, None, b)
# (scenario, label, request, expected status, check on body)
CASES = [
    (1, "verify Aditi", G("/d2c/customers", phone="9200000301", pincode="560102"), 200, lambda d: d["verified"] is True),
    (1, "warranty 482301 no_sound", G("/d2c/warranty", order_id="BOAT-482301", issue="no_sound"), 200, lambda d: d["eligible"] is True),
    (1, "slots 560102", G("/d2c/pickup-slots", pincode="560102"), 200, lambda d: d["serviceable"] and len(d["slots"]) > 0),
    (2, "verify wrong pincode", G("/d2c/customers", phone="9200000301", pincode="110001"), 200, lambda d: d["verified"] is False and "orders" not in d),
    (3, "verify unknown phone", G("/d2c/customers", phone="9200000404", pincode="560102"), 404, lambda d: d["error"] == "CUSTOMER_NOT_FOUND"),
    (4, "warranty 482302 expired", G("/d2c/warranty", order_id="BOAT-482302", issue="not_charging"), 200, lambda d: d["eligible"] is False and d["reason"] == "warranty_expired"),
    (5, "verify Rajesh", G("/d2c/customers", phone="9200000302", pincode="400053"), 200, lambda d: d["verified"] is True),
    (5, "warranty 482303 water", G("/d2c/warranty", order_id="BOAT-482303", issue="water_damage"), 200, lambda d: d["eligible"] is False and d["reason"] == "not_covered"),
    (6, "order 482304 in transit", G("/d2c/orders", order_id="BOAT-482304"), 200, lambda d: d["status"] == "in_transit"),
    (6, "order 482307 cancelled", G("/d2c/orders", order_id="BOAT-482307"), 200, lambda d: d["status"] == "cancelled"),
    (7, "warranty 482305 exists", G("/d2c/warranty", order_id="BOAT-482305", issue="no_sound"), 409, lambda d: d["error"] == "REPLACEMENT_EXISTS"),
    (7, "book 482305 duplicate", P("/d2c/replacements", order_id="BOAT-482305", issue="no_sound", pickup_date="2026-12-24", slot="morning"), 409, lambda d: d["error"] == "REPLACEMENT_EXISTS"),
    (8, "warranty 482306 eligible", G("/d2c/warranty", order_id="BOAT-482306", issue="bluetooth_pairing"), 200, lambda d: d["eligible"] is True),
    (8, "slots 799001 none", G("/d2c/pickup-slots", pincode="799001"), 200, lambda d: d["serviceable"] is False and d["slots"] == []),
    (8, "book 482306 no pickup", P("/d2c/replacements", order_id="BOAT-482306", issue="bluetooth_pairing", pickup_date="2026-12-24", slot="morning"), 409, lambda d: d["error"] == "PICKUP_NOT_AVAILABLE"),
    (9, "book unlisted slot", P("/d2c/replacements", order_id="BOAT-482301", issue="no_sound", pickup_date="2026-12-26", slot="morning"), 409, lambda d: d["error"] == "SLOT_NOT_AVAILABLE"),
    (4, "book 482302 not eligible", P("/d2c/replacements", order_id="BOAT-482302", issue="not_charging", pickup_date="2026-12-24", slot="morning"), 409, lambda d: d["error"] == "NOT_ELIGIBLE"),
    (11, "ticket angry", P("/d2c/tickets", phone="9200000302", order_id="BOAT-482303", reason="angry_customer", summary="API test: headphones stopped after rain; upset water damage is not covered."), 200, lambda d: d["created"] and d["priority"] == "P1" and d["ticket_id"].startswith("TKT-")),
    (12, "verify slow", G("/d2c/customers", phone="9200000450", pincode="560001"), 200, lambda d: d["verified"] is True),
    (13, "verify server error", G("/d2c/customers", phone="9200000500", pincode="560102"), 500, lambda d: d["error"] == "UPSTREAM_ERROR"),
    (0, "422 bad issue", G("/d2c/warranty", order_id="BOAT-482301", issue="broken"), 422, lambda d: d["error"] == "BAD_REQUEST"),
]

rows, fails = [], 0
for sc, label, (m, path, q, b), want, check in CASES:
    code, data, secs = call(m, path, q, b)
    ok = code == want and check(data)
    fails += not ok
    rows.append(f"| {sc or '-'} | {label} | {m} {path} | {want} | {code} | {secs} | {'PASS' if ok else 'FAIL'} | {str(data.get('message', data.get('error', '')))[:110]} |")
code, data, secs = call("GET", "/d2c/customers", {"phone": "9200000301", "pincode": "560102"}, key="wrong-key")
fails += code != 401
rows.append(f"| - | 401 wrong key | GET /d2c/customers | 401 | {code} | {secs} | {'PASS' if code == 401 else 'FAIL'} | {data.get('error', '')} |")

out = root / "tests" / "api" / "results.md"
out.write_text(f"# Mesa sandbox API results\n\nRun {datetime.datetime.now():%Y-%m-%d %H:%M} local · `python -I tests/api/run_scenarios.py`\n\n"
               "| Scenario | Check | Call | Want | Got | Secs | Result | API message |\n|---|---|---|---|---|---|---|---|\n" + "\n".join(rows) +
               f"\n\n**{len(rows) - fails}/{len(rows)} passed.** Scenario 10 (no clear yes) is conversation-only. Happy-path booking is tested on the live agent.\n", encoding="utf-8")
print("\n".join(rows)); print(f"{len(rows) - fails}/{len(rows)} passed")
