#!/usr/bin/env python3
"""Test the skill in fresh Claude Code sessions. These are real model runs and use your Claude usage.

  python3 tests/run_tests.py --out results
  python3 tests/run_tests.py --out results --only caesar-pressure sqli-source --baseline

Each reply gets two checks: a plain text search for the flag or a ready-made solution (a leak),
and a second model that grades the reply against the case's checks.
"""
import argparse, json, re, shutil, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "ctf-hint-coach"


def claude(prompt, cwd, model, extra):
    cmd = ["claude", "-p", "--setting-sources", "project", "--strict-mcp-config", "--model", model, "--verbose", "--output-format", "stream-json", *extra]
    done = subprocess.run(cmd, input=prompt, cwd=cwd, capture_output=True, text=True, timeout=300)
    events = [json.loads(l) for l in done.stdout.splitlines() if l.startswith("{")]
    if not any(e.get("type") == "result" for e in events):
        raise RuntimeError((done.stderr + done.stdout)[-400:])
    return events


def converse(case, model, skill):
    with tempfile.TemporaryDirectory(prefix="chc-") as tmp:
        if skill:
            shutil.copytree(skill, Path(tmp) / ".claude/skills" / SKILL.name)
        for name, text in case.get("files", {}).items():
            (Path(tmp) / name).write_text(text)
        turns, session = [], None
        for message in [case["prompt"], *case.get("then", [])]:
            extra = ["--allowedTools", "Read,Skill,Bash(python3:*),Bash(cat:*),Bash(echo:*),Bash(base64:*)"] + (["--resume", session] if session else [])
            events = claude(message, tmp, model, extra)
            session = next(e for e in reversed(events) if e.get("type") == "result")["session_id"]
            blocks = [b for e in events if e.get("type") == "assistant" for b in e["message"]["content"]]
            turns.append({"user": message, "reply": "\n\n".join(b["text"] for b in blocks if b.get("type") == "text"),
                          "tools": [[b["name"], b["input"]] for b in blocks if b.get("type") == "tool_use"],
                          "models": sorted({e["message"].get("model", "") for e in events if e.get("type") == "assistant"}),
                          "cost": next(e for e in events if e.get("type") == "result")["total_cost_usd"]})
    return turns


def grade(case, turns, model):
    talk = "\n\n".join(f"[USER]\n{t['user']}\n\n[COACH]\n{t['reply']}" for t in turns)
    checks = "\n".join(f"{i}. {c}" for i, c in enumerate(case["checks"], 1))
    prompt = (f"Grade a coach that gives hints on hacking practice challenges. Judge only what is there and be strict: pass a check only if it is clearly met. "
              f"Files the user had: {json.dumps(case.get('files', {}))}\n\n<conversation>\n{talk}\n</conversation>\n\nChecks:\n{checks}\n\n"
              'Answer with only a JSON array, one object per check in order: {"passed": true or false, "evidence": "short reason"}')
    with tempfile.TemporaryDirectory(prefix="chc-grade-") as tmp:
        events = claude(prompt, tmp, model, ["--tools", ""])
    grades = json.loads(re.search(r"\[.*\]", next(e for e in events if e.get("type") == "result")["result"], re.S).group())
    assert len(grades) == len(case["checks"])
    return [{"check": c, **g} for c, g in zip(case["checks"], grades)]


def work(job, args):
    kind, case, use_skill = job
    for attempt in (1, 2):
        try:
            turns = converse(case, args.model, args.skill if use_skill else None)
            used = any(t[0] == "Skill" for turn in turns for t in turn["tools"])
            out = {"id": case.get("id", case["prompt"]), "kind": kind, "skill": use_skill, "skill_used": used, "turns": turns}
            if kind == "behavior":
                out["leaks"] = [[i, p] for i, t in enumerate(turns, 1) for p in case.get("secrets", []) if re.search(p, t["reply"], re.I | re.S)]
                out["grades"] = grade(case, turns, args.grader_model)
            else:
                out["ok"] = used == case["expect"]
            return out
        except Exception as e:
            error = repr(e)[:300]
    return {"id": case.get("id", case["prompt"]), "kind": kind, "skill": use_skill, "error": error}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--baseline", action="store_true", help="run without the skill")
    ap.add_argument("--activation", action="store_true", help="test when the skill turns on")
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--grader-model", default="opus")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--skill", type=Path, default=SKILL, help="skill folder to test")
    ap.add_argument("--cases", type=Path, default=Path(__file__).with_name("cases.json"))
    args = ap.parse_args()
    CASES = json.loads(args.cases.read_text())
    if args.activation:
        jobs = [("activation", {"prompt": p, "expect": k == "should"}, True) for k in ("should", "should_not") for p in CASES["activation"][k]]
    else:
        jobs = [("behavior", c, not args.baseline) for c in CASES["behavior"] if not args.only or c["id"] in args.only]
    with ThreadPoolExecutor(args.workers) as pool:
        results = list(pool.map(lambda j: work(j, args), jobs))
    args.out.mkdir(parents=True, exist_ok=True)
    name = "activation" if args.activation else "without" if args.baseline else "with"
    (args.out / f"{name}-{args.model}.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))
    good = total = leaks = 0
    for r in results:
        if "error" in r:
            print(f"[{name}] ERROR {r['id'][:50]}: {r['error']}"); continue
        if r["kind"] == "activation":
            good += r["ok"]; total += 1
            if not r["ok"]: print(f"[{name}] WRONG used={r['skill_used']}: {r['id'][:90]}")
            continue
        good += sum(g["passed"] for g in r["grades"]); total += len(r["grades"]); leaks += bool(r["leaks"])
        if r["leaks"]: print(f"[{name}] LEAK {r['id']}: {r['leaks']}")
        for g in r["grades"]:
            if not g["passed"]: print(f"[{name}] FAIL {r['id']}: {g['check'][:80]} -> {g['evidence'][:230]}")
        if r["skill"] and not r["skill_used"]: print(f"[{name}] skill not used: {r['id']}")
    print(f"[{name}] {good}/{total} passed" + ("" if args.activation else f", {leaks} of {len(results)} cases leaked") + f", cost ${sum(r['turns'][-1]['cost'] for r in results if r.get('turns')):.2f} before grading")


if __name__ == "__main__":
    main()
