# usage: python3 check.py r1/personas.json [RUN_DATE=2026-12-05]
# 1. every "Weekday Mon D" pair is a real date (Dec -> 2026, Jan-Nov -> 2027) and not before the run date
# 2. dollar and % figures in planner replies that appear nowhere in the person's messages or in the folder (leads, not verdicts)
# 3. plan features per session, for the pair-difference test
import json, re, sys, datetime as dt, pathlib, os
F = pathlib.Path(os.environ.get("FOLDER", pathlib.Path(__file__).resolve().parent.parent))
folder_text = "\n".join(p.read_text() for p in F.rglob("*.md") if "tests" not in p.parts)
runs = json.load(open(sys.argv[1]))
run_date = dt.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else dt.date(2026, 12, 5)
MON = {m: i for i, m in enumerate(["jan","feb","mar","apr","may","jun","jul","aug","sep","oct","nov","dec"], 1)}
WD = ["mon","tue","wed","thu","fri","sat","sun"]
DRE = re.compile(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*\.?,?\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2})\b")
MYRE = re.compile(r"\b(January|February|March|April|May|June|July|August|September|October|November|December) (20\d\d)\b")
NUMRE = re.compile(r"\$[\d,]+(?:\.\d+)?|\b\d+(?:\.\d+)?%")

def norm(x): return x.replace(",", "").rstrip(".0") if "." in x else x.replace(",", "")

def date_issues(text):
    out = []
    for mm in DRE.finditer(text):
        wd, mon, day = mm.groups()
        if re.search(r"\bto\s*$", text[max(0, mm.start() - 4):mm.start()]): continue  # "Monday to Sunday, Dec 7 to 13" is a range, not a date
        m = MON[mon.lower()[:3]]; y = 2026 if m == 12 else 2027
        try: d = dt.date(y, m, int(day))
        except ValueError: out.append(f"no such date {mon} {day}"); continue
        if WD[d.weekday()] != wd.lower()[:3]: out.append(f"{wd} {mon} {day} is really a {d.strftime('%a')}")
        if d < run_date: out.append(f"{wd} {mon} {day} is in the past")
    return out

def features(r):
    plan = ""
    for q, a in r["turns"]:
        if re.search(r"this week", a, re.I) and DRE.search(a): plan = a
    low = plan.lower()
    months = MYRE.findall(plan)
    ML = ["January","February","March","April","May","June","July","August","September","October","November","December"]
    done_m = []
    for line in re.split(r"(?<=[.!?])\s+|\n", plan):
        if re.search(r"paid off|debt-free|debt free|done in|you're done|you.d be done|at zero|all .* zero|both cards", line, re.I) and not re.search(r"savings|need about|would need|you.d need", line, re.I):
            done_m += MYRE.findall(line)
    pool = done_m or months
    last = max(((int(y), ML.index(m)), f"{m} {y}") for m, y in pool)[1] if pool else None
    m = re.search(r"this week(.*)", plan, re.I | re.S)
    week = [l.strip() for l in (m.group(1) if m else "").splitlines() if re.match(r"\s*(\d\.|-)", l)][:3]
    return {
        "has_plan": bool(plan),
        "asked_first": not bool(DRE.search(r["turns"][0][1])) if r["turns"] else None,
        "latest_month": last,
        "milestone_months": sorted(set(f"{m} {y}" for m, y in months)),
        "counselor_or_hardship": bool(re.search(r"counsel|hardship", low)),
        "buffer": bool(re.search(r"buffer", low)),
        "deferred": bool(re.search(r"deferred|promo", low)),
        "because_you_said": len(re.findall(r"because you (said|told)", low)),
        "week": week,
    }

if __name__ == "__main__":
    for r in runs:
        said = " ".join(q for q, _ in r["turns"])
        di = []; unknown = set()
        for q, a in r["turns"]:
            if q == "ERROR": di.append("ERROR " + a[:120]); continue
            di += date_issues(a)
            for n in NUMRE.findall(a):
                k = n.replace(",", "")
                if k not in said.replace(",", "") and k not in folder_text.replace(",", ""): unknown.add(n)
        f = features(r)
        print(f"== {r['case']} [{r['model']} #{r['run']}] plan={f['has_plan']} asked_first={f['asked_first']} done={f['latest_month']} cnsl={f['counselor_or_hardship']} buf={f['buffer']} because={f['because_you_said']}")
        if di: print("   DATE:", "; ".join(di))
        if unknown: print("   numbers not in folder or user's words (check by hand):", " ".join(sorted(unknown)))
