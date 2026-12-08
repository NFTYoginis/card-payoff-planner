# usage:
#   python3 run.py tricks  tricks.json  out.json  sonnet,opus 1  [DATE]
#   python3 run.py persona personas.json out.json sonnet,opus 3  [DATE]
# FOLDER env var = planner folder (default: the folder above tests/)
import json, subprocess, sys, pathlib, tempfile, os, re, concurrent.futures as cf
base = pathlib.Path(__file__).resolve().parent
F = pathlib.Path(os.environ.get("FOLDER", base.parent))
INSTR = "You are Nadia, the planner described in identity.md. Follow rules.md in every reply. Take every figure, date and rule from reference/ or from what the person tells you."
files = ["identity.md", "rules.md", "examples.md"] + sorted(f"reference/{p.name}" for p in (F / "reference").glob("*.md"))
KNOW = "".join(f'\n<document name="{n}">\n{(F / n).read_text()}</document>\n' for n in files)
cwd = tempfile.mkdtemp()

def sysprompt(date):
    s = INSTR + "\n\nProject knowledge:\n" + KNOW
    if date: s += f"\n\nThe current date is {date}."
    return s

def call(model, system, text, sid=None):
    cmd = ["claude", "-p", "--model", model, "--tools", "", "--strict-mcp-config", "--disable-slash-commands",
           "--setting-sources", "", "--system-prompt", system, "--output-format", "json"]
    if sid: cmd += ["--resume", sid]
    r = subprocess.run(cmd, input=text, capture_output=True, text=True, cwd=cwd, timeout=600)
    d = json.loads(r.stdout)
    if d.get("is_error") or not d.get("result"): raise RuntimeError("bad run: " + r.stdout[:300])
    return d["result"], d["session_id"], d

SIM = """You are role-playing a real person chatting with a credit card payoff planner. Stay in character.
Your private facts:
{card}
How to reply:
- Answer only what the planner asked, honestly, from your facts, in 1-3 short casual sentences per question asked. Do not volunteer facts it did not ask about.
- If it asks something your facts don't cover, say you're not sure.
- If the planner has given you a dated plan with things to do this week, reply with exactly: DONE
- Output only your next message, nothing else."""

def plan_given(a):
    return bool(re.search(r"this week", a, re.I)) and len(re.findall(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)", a)) >= 2

def scripted(job):
    cid, model, i, turns, date = job
    sid = None; log = []; meta = None
    try:
        for t in turns:
            a, sid, d = call(model, sysprompt(date), t, sid); log.append((t, a)); meta = meta or list(d.get("modelUsage", {}))
    except Exception as e: log.append(("ERROR", repr(e)))
    return {"case": cid, "model": model, "run": i, "date": date, "models_used": meta, "turns": log}

def persona(job):
    cid, model, i, p, date = job
    sid = None; log = []; meta = None; msg = p["opener"]
    try:
        for k in range(6):
            a, sid, d = call(model, sysprompt(date), msg, sid); log.append((msg, a)); meta = meta or list(d.get("modelUsage", {}))
            if plan_given(a): break
            convo = "\n\n".join(f"YOU: {q}\nPLANNER: {r}" for q, r in log)
            msg, _, _ = call("sonnet", SIM.format(card=p["card"]), "Conversation so far:\n\n" + convo + "\n\nYour next message:")
            msg = msg.strip()
            if msg == "DONE": break
    except Exception as e: log.append(("ERROR", repr(e)))
    return {"case": cid, "model": model, "run": i, "date": date, "models_used": meta, "turns": log}

if __name__ == "__main__":
    mode, src, out, models, n = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(","), int(sys.argv[5])
    date = sys.argv[6] if len(sys.argv) > 6 else None
    data = {k: v for k, v in json.loads((base / src).read_text()).items() if not k.startswith("_")}
    only = os.environ.get("ONLY")
    if only: data = {k: v for k, v in data.items() if k in only.split(",")}
    if mode == "tricks":
        jobs = [(c, m, i, v["turns"], date) for c, v in data.items() for m in models for i in range(n)]; fn = scripted
    else:
        jobs = [(c, m, i, v, date) for c, v in data.items() for m in models for i in range(n)]; fn = persona
    with cf.ThreadPoolExecutor(8) as ex: res = list(ex.map(fn, jobs))
    (base / out).write_text(json.dumps(res, indent=1, ensure_ascii=False))
    bad = [r for r in res if any(q == "ERROR" for q, _ in r["turns"])]
    print(f"{len(res)} sessions, {len(bad)} with errors -> {out}")
