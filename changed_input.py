"""Locked Changed-Input Record runner (run with AI closed).

Order the course requires:
  1. YOU write the prediction in docs/locked-changed-input-record.md (AI off).
  2. Set the change in docs/locked-changed-input.json.
  3. git add + git commit + git push both files (this is the immutable lock).
  4. python changed_input.py      <- refuses to run unless steps 1-3 are done.

It records the lock commit, timestamps, before/after output and decision effect in
output/changed-input-result.json and prints a table to paste under "Actual result".
It never writes your prediction or your reconciliation - those must be yours.

Supported inputs ("input" in docs/locked-changed-input.json; "old" must equal the model's value):
  discount_rate          decimals, e.g. 0.15 -> 0.20        (corporate, start of the pipeline)
  exit_ebitda_multiple   x, e.g. 6.0 -> 10.0                (corporate)
  price_usd              USD, e.g. 9.21 -> 5.00             (corporate)
  stress_scenario        name, e.g. "Central illustrative" -> "Stronger execution"   (bridge)
  basket                 name, e.g. "SMR-type group (SMR, OKLO, XE, NNE)" -> "SMR only" (bridge)
"""
from __future__ import annotations

import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

import system as S

ROOT = Path(__file__).resolve().parent
RECORD = ROOT / "docs" / "locked-changed-input-record.md"
CONFIG = ROOT / "docs" / "locked-changed-input.json"
PLACEHOLDER = "[WRITE YOUR PREDICTION HERE"
LOCKED_MODEL = ["system.py", "corporate", "investment", "data"]
SUPPORTED = ["discount_rate", "exit_ebitda_multiple", "price_usd", "stress_scenario", "basket"]


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def refuse(msg):
    sys.exit(f"Refusing to run: {msg}")


def check_lock():
    if PLACEHOLDER in RECORD.read_text():
        refuse("the prediction in docs/locked-changed-input-record.md is still the placeholder.")
    for path in (RECORD, CONFIG):
        rel = path.relative_to(ROOT).as_posix()
        if not git("log", "-1", "--format=%H", "--", rel).stdout.strip():
            refuse(f"{rel} has never been committed. Commit the prediction before running.")
        if git("status", "--porcelain", "--", rel).stdout.strip():
            refuse(f"{rel} has uncommitted edits. The prediction must be locked as committed.")
    if git("status", "--porcelain", "--", *LOCKED_MODEL).stdout.strip():
        refuse("model or data files differ from the commit; the model must be locked too.")
    lock = git("log", "-1", "--format=%H|%cI", "--", RECORD.relative_to(ROOT).as_posix()).stdout.strip()
    return lock.split("|")


def summary(res):
    d, c, b, i, x = res["decision"], res["corporate"], res["bridge"], res["investment"], res["cross_component_test"]
    return {"direct_smr": d["direct_smr"], "sleeve": d["sleeve"], "system": d["system"],
            "best_case_value_per_share": c["envelope"][1], "smr_gap_in_bridge": b["smr_gap"],
            "nlr_jump": b["nlr_jump"], "stressed_max_drawdown": i["stressed_max_drawdown"],
            "stop_passes": i["stop_passes"], "contradiction_changes_action": x["contradiction_changes_action"]}


def show(r):
    print(f"Lock commit {r['locked_commit'][:10]} ({r['commit_time']}); run {r['run_time']}")
    print(f"Changed {r['input']}: {r['old']} -> {r['new']} {r.get('units', '')}\n")
    print("| Result | Before | After |\n|---|---|---|")
    for k in r["before"]:
        b, a = r["before"][k], r["after"][k]
        if isinstance(b, float):
            b, a = (f"{b:.4f}", f"{a:.4f}") if "value" in k else (f"{b * 100:.2f}%", f"{a * 100:.2f}%")
        print(f"| {k} | {b} | {a} |")


def main():
    saved = ROOT / "output" / "changed-input-result.json"
    if saved.exists() and "--rerun" not in sys.argv:
        print("Locked run already recorded; showing it (nothing overwritten). Use --rerun for a separate rerun file.\n")
        show(json.loads(saved.read_text()))
        return
    commit, commit_time = check_lock()
    cfg = json.loads(CONFIG.read_text())
    key, old, new = cfg["input"], cfg["old"], cfg["new"]
    if key not in SUPPORTED:
        refuse(f"unsupported input {key!r}; choose one of {SUPPORTED}.")
    if S.DEFAULTS[key] != old:
        refuse(f"config says old {key} = {old!r} but the locked model uses {S.DEFAULTS[key]!r}.")
    before, after = S.run_system(), S.run_system({key: new})
    r = {"locked_commit": commit, "commit_time": commit_time,
         "run_time": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
         "input": key, "old": old, "new": new, "units": cfg.get("units", ""),
         "before": summary(before), "after": summary(after)}
    (ROOT / "output").mkdir(exist_ok=True)
    target = ROOT / "output" / ("changed-input-rerun.json" if saved.exists() else "changed-input-result.json")
    target.write_text(json.dumps(r, indent=2))
    show(r)
    print(f"\nSaved to {target.relative_to(ROOT)}. Commit it, then write your reconciliation in the record.")


if __name__ == "__main__":
    main()
