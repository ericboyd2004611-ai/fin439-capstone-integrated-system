"""Load-bearing generative-AI component: the disclosure trigger reader.

What it does that the code cannot: read unstructured NuScale disclosure prose (10-Q, 8-K, press
release) and pull out the three facts the committee's reversal triggers depend on:
  1. binding customer orders for NuScale Power Modules (Project 1's re-underwrite trigger),
  2. new equity raised or authorized (dilution / funding-gap trigger),
  3. going-concern or liquidity-runway language (funding trigger).
The output sets the trigger status shown with the decision (see triggers()).

Guard (guard()): the model's JSON is accepted ONLY if
  - it parses and matches the schema,
  - every "quote" appears word-for-word in the pasted source text (whitespace-normalized), and
  - every number the model reports (orders, modules, $ amounts) appears inside its own quote.
Anything else is REJECTED item by item, with the reason. A rejected item never sets a trigger.

Access route: Purdue GenAI Studio API (OpenAI-compatible chat completions), key in .env as
GENAI_API_KEY. If the key is missing or the API fails, the documented manual protocol is used:
the app shows the exact prompt, you run it in the GenAI Studio web chat, paste the reply, and
the same guard() runs on it.
"""
from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request

API_URL = "https://genai.rcac.purdue.edu/api/chat/completions"
DEFAULT_MODEL = "gpt-oss:120b"

SYSTEM_PROMPT = """You extract facts from a company disclosure for an investment committee.
Return ONLY a JSON object, no prose, with exactly these keys:
{
  "binding_orders": [{"customer": str, "modules": int or null, "quote": str}],
  "equity_raises": [{"amount_usd_m": number or null, "quote": str}],
  "going_concern_or_runway": [{"statement": str, "quote": str}]
}
Rules: "quote" must be copied EXACTLY, word for word, from the text (one sentence or less).
Only list a binding order if the text says the contract is binding/definitive/firm; MOUs,
partnerships, prospective customers and plans are NOT binding orders. If nothing qualifies,
return an empty list for that key. amount_usd_m is in millions of US dollars."""


def build_prompt(text: str) -> list[dict]:
    return [{"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": "Disclosure text:\n<<<\n" + text.strip() + "\n>>>"}]


def manual_prompt(text: str) -> str:
    """Exact prompt for the manual protocol (paste into GenAI Studio's web chat)."""
    return SYSTEM_PROMPT + "\n\nDisclosure text:\n<<<\n" + text.strip() + "\n>>>"


def load_env(path=".env"):
    """Read KEY=VALUE lines from .env without printing or logging them."""
    try:
        with open(path) as f:
            for line in f:
                if "=" in line and not line.lstrip().startswith("#"):
                    k, v = line.strip().split("=", 1)
                    os.environ.setdefault(k.strip(), v.strip().strip('"'))
    except FileNotFoundError:
        pass


def call_genai(text: str, model: str | None = None, timeout: int = 90) -> str:
    """One chat-completions call. Raises RuntimeError with a safe message (never the key)."""
    load_env()
    key = os.environ.get("GENAI_API_KEY", "")
    if not key:
        raise RuntimeError("GENAI_API_KEY is not set (copy .env.example to .env and add your key).")
    body = json.dumps({"model": model or os.environ.get("GENAI_MODEL", DEFAULT_MODEL),
                       "messages": build_prompt(text), "stream": False}).encode()
    req = urllib.request.Request(API_URL, data=body, method="POST",
                                 headers={"Authorization": f"Bearer {key}",
                                          "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"GenAI Studio returned HTTP {e.code}.") from None
    except (urllib.error.URLError, TimeoutError) as e:
        raise RuntimeError(f"Could not reach GenAI Studio ({type(e).__name__}).") from None
    try:
        return data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("GenAI Studio reply had no message content.") from None


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("’", "'").replace("“", '"').replace("”", '"')).strip().lower()


def _numbers_in(s: str) -> set[float]:
    out = set()
    for m in re.findall(r"\d[\d,]*\.?\d*", s):
        try:
            out.add(float(m.replace(",", "")))
        except ValueError:
            pass
    return out


def _parse_json(raw: str):
    raw = raw.strip()
    fence = re.search(r"```(?:json)?\s*(.*?)```", raw, re.S)
    if fence:
        raw = fence.group(1)
    start, end = raw.find("{"), raw.rfind("}")
    if start < 0 or end < start:
        raise ValueError("no JSON object in the reply")
    return json.loads(raw[start:end + 1])


SCHEMA = {"binding_orders": ("customer", "quote"), "equity_raises": ("quote",),
          "going_concern_or_runway": ("statement", "quote")}


def guard(raw_reply: str, source_text: str) -> dict:
    """Validate the model's reply against the source. Returns accepted and rejected items."""
    result = {"status": "OK", "accepted": {k: [] for k in SCHEMA}, "rejected": [], "error": None}
    try:
        data = _parse_json(raw_reply)
    except (ValueError, json.JSONDecodeError) as e:
        return {**result, "status": "REJECTED", "error": f"Unparseable reply: {e}"}
    if not isinstance(data, dict) or set(data) - set(SCHEMA):
        return {**result, "status": "REJECTED", "error": f"Unexpected keys: {sorted(set(data) - set(SCHEMA)) if isinstance(data, dict) else type(data).__name__}"}
    src = _norm(source_text)
    for key, required in SCHEMA.items():
        items = data.get(key, [])
        if not isinstance(items, list):
            result["rejected"].append({"field": key, "item": items, "reason": "not a list"})
            continue
        for item in items:
            reason = None
            if not isinstance(item, dict) or any(not isinstance(item.get(r), str) or not item.get(r).strip() for r in required):
                reason = f"missing required field(s) {required}"
            elif _norm(item["quote"]) not in src:
                reason = "quote not found word-for-word in the source text"
            else:
                q_nums = _numbers_in(item["quote"])
                for f in ("modules", "amount_usd_m"):
                    v = item.get(f)
                    if v is None:
                        continue
                    if not isinstance(v, (int, float)):
                        reason = f"{f} is not a number"
                    elif f == "modules" and float(v) not in q_nums:
                        reason = f"{f}={v} does not appear in its quote"
                    elif f == "amount_usd_m" and not ({float(v), float(v) * 1000, float(v) * 1e6} & q_nums
                                                       or any(abs(n - v) < 0.051 for n in q_nums)):
                        reason = f"{f}={v} does not appear in its quote (as millions, thousands or dollars)"
            if reason:
                result["rejected"].append({"field": key, "item": item, "reason": reason})
            else:
                result["accepted"][key].append(item)
    if result["rejected"]:
        result["status"] = "PARTIAL" if any(result["accepted"].values()) else "REJECTED"
    return result


def triggers(guarded: dict) -> list[dict]:
    """Map guard-accepted facts to the committee's triggers. Rejected items set nothing."""
    acc = guarded["accepted"]
    return [
        {"trigger": "Binding module order disclosed",
         "status": "FIRED - re-underwrite Project 1 with the order's price and timing" if acc["binding_orders"] else "not fired",
         "evidence": [i["quote"] for i in acc["binding_orders"]]},
        {"trigger": "New equity raised/authorized (dilution; share count may be stale)",
         "status": "FIRED - refresh the diluted share count before using the valuation" if acc["equity_raises"] else "not fired",
         "evidence": [i["quote"] for i in acc["equity_raises"]]},
        {"trigger": "Going-concern / runway language",
         "status": "FIRED - treat the Delayed case as the base stress" if acc["going_concern_or_runway"] else "not fired",
         "evidence": [i["quote"] for i in acc["going_concern_or_runway"]]},
    ]


def read_disclosure(text: str, raw_reply: str | None = None) -> dict:
    """API route if raw_reply is None, else manual protocol with the pasted reply."""
    route = "manual protocol (pasted GenAI Studio reply)" if raw_reply is not None else "Purdue GenAI Studio API"
    if raw_reply is None:
        raw_reply = call_genai(text)
    g = guard(raw_reply, text)
    return {"route": route, "raw_reply": raw_reply, "guard": g, "triggers": triggers(g)}
