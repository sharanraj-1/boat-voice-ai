"""Builds the six Mesa tool JSONs (integrations/*.json, key as placeholder) and creates/updates the Bolna agent.
Usage: python -I deployment/deploy_bolna.py   (reads .env; creates the agent if BOLNA_AGENT_ID is empty, else PUTs it)
Optional .env: TRANSFER_NUMBER=+91XXXXXXXXXX adds the Transfer Call tool."""
import json, pathlib, re, urllib.request, urllib.error

root = pathlib.Path(__file__).resolve().parents[1]
envp = root / ".env"
env = dict(l.split("=", 1) for l in envp.read_text(encoding="utf-8-sig").splitlines() if "=" in l and not l.startswith("#"))
env = {k.strip(): v.strip() for k, v in env.items()}
BASE = env["MESA_BASE_URL"]
PH = "<MESA_API_KEY>"

def tool(name, desc, filler, method, path, props, required):
    return {"name": name, "description": desc, "pre_call_message": filler,
            "parameters": {"type": "object", "properties": {k: {"type": "string", "description": v} for k, v in props.items()}, "required": required},
            "key": "custom_task",
            "value": {"method": method, "param": {k: f"%({k})s" for k in props}, "url": BASE + path, "api_token": f"Bearer {PH}", "headers": {}}}

# Names, descriptions, fillers, params: PDF pages 20-25.
TOOLS = [
    tool("verify_customer", "Use this first, as soon as the caller has told you both their mobile number and their delivery pincode. It verifies the caller and returns their name and orders. If verified is false, ask for the pincode again; never share order details before verified is true.",
         "Thank you. One moment while I find your orders.", "GET", "/d2c/customers",
         {"phone": "Caller's 10-digit mobile number, digits only, for example 9200000301.", "pincode": "6-digit delivery pincode the caller says, digits only, for example 560102."}, ["phone", "pincode"]),
    tool("get_order_status", "Use this when the caller asks where their order is, or when you need the product, delivery date or warranty end date of one order. Call it only after verify_customer, with an order_id from that result.",
         "Let me check that order for you.", "GET", "/d2c/orders",
         {"order_id": "Order ID in the format BOAT-482301. If the caller says only the digits, send the digits."}, ["order_id"]),
    tool("check_warranty", "Use this after the caller has said which order is faulty and what is wrong with it. It says whether a free replacement is possible. Map the caller's words to one issue value. Do not offer a replacement unless eligible is true.",
         "Let me check your warranty.", "GET", "/d2c/warranty",
         {"order_id": "Order ID, for example BOAT-482301.", "issue": "One of: no_sound, not_charging, bluetooth_pairing, battery_drain, physical_damage, water_damage. Use physical_damage if the product is cracked or broken, water_damage if it got wet."}, ["order_id", "issue"]),
    tool("get_pickup_slots", "Use this only after check_warranty returned eligible true and the caller wants a replacement. It lists the pickup dates and slots for the caller's pincode. Read the options and let the caller choose. If serviceable is false, offer to raise a ticket instead.",
         "Let me see when our courier can pick it up.", "GET", "/d2c/pickup-slots",
         {"pincode": "6-digit pincode from verify_customer."}, ["pincode"]),
    tool("book_replacement", "Use this only after the caller has picked one pickup date and slot from get_pickup_slots and said a clear yes to the replacement. Read the replacement number back slowly.",
         "Perfect. I am booking your replacement now.", "POST", "/d2c/replacements",
         {"order_id": "Order ID, for example BOAT-482301.", "issue": "Same issue value you sent to check_warranty.", "pickup_date": "Date the caller chose, in YYYY-MM-DD format, for example 2026-12-24.", "slot": "Slot the caller chose: morning, afternoon or evening."},
         ["order_id", "issue", "pickup_date", "slot"]),
    tool("raise_ticket", "Use this before any transfer to a human, or when you cannot solve the problem: the caller is angry or asks for a person, the product arrived damaged, the wrong item came, they want a refund, the issue is not covered, or there is no pickup at their pincode. Confirm the summary with the caller first.",
         "I understand. Let me raise this with a specialist right away.", "POST", "/d2c/tickets",
         {"phone": "Caller's 10-digit mobile number.", "reason": "One of: damaged_on_arrival, wrong_item, refund_request, angry_customer, other.", "summary": "One or two sentences: what the caller said and what you already tried.", "order_id": "Order ID if known, for example BOAT-482303. Leave empty if not known."},
         ["phone", "reason", "summary"]),
]

for t in TOOLS:
    (root / "integrations" / f"{t['name'].replace('_', '-')}.json").write_text(json.dumps(t, indent=2), encoding="utf-8")

def live(t):  # real key only in the outgoing request
    return json.loads(json.dumps(t).replace(PH, env["MESA_API_KEY"]))

tools = [live(t) for t in TOOLS]
params = {t["name"]: {**t["value"], "pre_call_message": t["pre_call_message"]} for t in tools}
if env.get("TRANSFER_NUMBER"):
    tools.append({"name": "transfer_call_support", "key": "transfer_call", "pre_call_message": "Connecting you to a specialist now.",
                  "description": "Transfer the call to a human specialist. Use ONLY after raise_ticket succeeded and you have read the ticket ID to the caller.",
                  "parameters": {"type": "object", "properties": {"call_sid": {"type": "string", "description": "unique call id"}}, "required": ["call_sid"]}})
    params["transfer_call_support"] = {"method": "POST", "url": None, "api_token": None,
                                       "param": json.dumps({"call_transfer_number": env["TRANSFER_NUMBER"], "call_sid": "%(call_sid)s"})}

prompt = (root / "prompts" / "master-system-prompt.md").read_text(encoding="utf-8")

ANIKA = {"provider": "elevenlabs", "provider_config": {"voice": "Anika - Customer Care Agent", "voice_id": "90ipbRoKi4CpHXvKVtl0", "model": "eleven_v4_turbo"}}
def sarvam_voice(code):  # bulbul:v3 covers all 11 Indic languages with one voice set
    return {"provider": "sarvam", "provider_config": {"voice": "Priya", "voice_id": "priya", "model": "bulbul:v3", "language": code}}
LANGS = {code: {"transcriber": {"provider": "sarvam", "model": "saaras:v4", "language": code},
                "synthesizer": ANIKA if code in ("en", "hi") else sarvam_voice(code)}
         for code in ("en", "hi", "ta", "te", "kn", "ml", "bn", "mr", "gu")}
payload = {
    "agent_config": {
        "agent_name": "boAt Warranty Replacement - Riya",
        "agent_welcome_message": "Hi, this is Riya from boAt support. How can I help you today?",  # asking for the number first made callers' greetings go unanswered
        "tasks": [{
            "task_type": "conversation",
            "toolchain": {"execution": "parallel", "pipelines": [["transcriber", "llm", "synthesizer"]]},
            "tools_config": {
                "llm_agent": {"agent_type": "simple_llm_agent", "agent_flow_type": "streaming",
                              "llm_config": {"provider": "openai", "model": "gpt-4.1", "max_tokens": 250, "temperature": 0.2}},
                # Indian female customer-care voice; eleven_v4_turbo also speaks Hindi (Bolna docs: elevenlabs-voice)
                "synthesizer": {"provider": "elevenlabs", "provider_config": {"voice": "Anika - Customer Care Agent", "voice_id": "90ipbRoKi4CpHXvKVtl0", "model": "eleven_v4_turbo"},
                                "stream": True, "buffer_size": 400, "audio_format": "wav"},  # 250 gave audible gaps on a phone call
                # Sarvam Saaras is trained on Indian speech and accents (Bolna docs: sarvam-transcriber)
                "transcriber": {"provider": "sarvam", "model": "saaras:v4", "language": "en", "stream": True, "encoding": "linear16",
                                "sampling_rate": 16000, "endpointing": 500},  # 250 replied mid-sentence on real calls, then got cut off
                "multilingual_config": {"enabled": True, "active_language": "en", "languages": LANGS},
                "input": {"provider": "plivo", "format": "wav"},
                "output": {"provider": "plivo", "format": "wav"},
                "api_tools": {"tools": tools, "tools_params": params},
            },
            "task_config": {"call_terminate": 600, "hangup_after_silence": 15,
                            "number_of_words_for_interruption": 3},  # 1 let line noise cut Riya mid-word
        }],
    },
    "agent_prompts": {"task_1": {"system_prompt": prompt}},
}

def req(method, path, body=None):
    r = urllib.request.Request("https://api.bolna.ai" + path, method=method, data=json.dumps(body).encode() if body else None,
                               headers={"Authorization": f"Bearer {env['BOLNA_API_KEY']}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=30) as resp:
            return resp.status, json.loads(resp.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:2000]

aid = env.get("BOLNA_AGENT_ID", "")
code, res = req("PUT", f"/v2/agent/{aid}", payload) if aid else req("POST", "/v2/agent", payload)
print("deploy:", code, res)
if not aid and isinstance(res, dict) and res.get("agent_id"):
    aid = res["agent_id"]
    envp.write_text(re.sub(r"(?m)^BOLNA_AGENT_ID=.*$", f"BOLNA_AGENT_ID={aid}", envp.read_text(encoding="utf-8-sig")), encoding="utf-8")
assert code in (200, 201), "deploy failed"

code, got = req("GET", f"/v2/agent/{aid}")
dump = json.dumps(got, indent=2).replace(env["MESA_API_KEY"], PH)  # never write the key
(root / "deployment" / "bolna-agent-live.json").write_text(dump, encoding="utf-8")
api = got["tasks"][0]["tools_config"].get("api_tools") if isinstance(got, dict) else None  # GET returns tasks at top level
print("agent:", aid, "| GET", code, "| tools stored:", [t.get("name") for t in (api or {}).get("tools", [])] if isinstance((api or {}).get("tools"), list) else type((api or {}).get("tools")))
