# usage: python3 pairdiff.py r1/personas.json
# Same person (runs of P1, P1 vs P1twin) should be close; different people (P1, P2, P3) should be far apart.
import json, sys, itertools, difflib, statistics as st
from check import features
runs = [r for r in json.load(open(sys.argv[1])) if not any(q == "ERROR" for q, _ in r["turns"])]
f = {(r["case"], r["model"], r["run"]): features(r) for r in runs}

def mon(s):
    if not s: return None
    m, y = s.split()
    return int(y) * 12 + ["January","February","March","April","May","June","July","August","September","October","November","December"].index(m)

def dist(a, b):
    wa, wb = " ".join(a["week"]).lower(), " ".join(b["week"]).lower()
    week_sim = difflib.SequenceMatcher(None, wa, wb).ratio()
    ma, mb = set(a["milestone_months"]), set(b["milestone_months"])
    jac = len(ma & mb) / len(ma | mb) if ma | mb else 1
    da, db = mon(a["latest_month"]), mon(b["latest_month"])
    gap = abs(da - db) if da is not None and db is not None else None
    return week_sim, jac, gap

def group(name, pairs):
    rows = [dist(f[x], f[y]) for x, y in pairs]
    if not rows: return
    gaps = [g for _, _, g in rows if g is not None]
    print(f"{name:28s} n={len(rows):3d}  week-text sim {st.mean(r[0] for r in rows):.2f}  milestone-month overlap {st.mean(r[1] for r in rows):.2f}  debt-free gap (months) median {st.median(gaps) if gaps else '-'} min {min(gaps) if gaps else '-'}")

keys = list(f)
for model in sorted({k[1] for k in keys}):
    print(f"\n### {model}")
    ks = [k for k in keys if k[1] == model]
    same = [(a, b) for a, b in itertools.combinations(ks, 2) if a[0] == b[0]]
    twin = [(a, b) for a in ks for b in ks if a[0] == "P1" and b[0] == "P1twin"]
    group("same persona, re-run", same)
    group("P1 vs reworded twin", twin)
    for x, y in [("P1", "P2"), ("P1", "P3"), ("P2", "P3")]:
        group(f"{x} vs {y}", [(a, b) for a in ks for b in ks if a[0] == x and b[0] == y])
    print("debt-free month per session:")
    for k in sorted(ks): print(f"   {k[0]:7s} #{k[2]} {f[k]['latest_month']}  cnsl={f[k]['counselor_or_hardship']} because={f[k]['because_you_said']} plan={f[k]['has_plan']}")
