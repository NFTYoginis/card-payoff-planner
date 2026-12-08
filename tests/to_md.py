# usage: python3 to_md.py r2/personas.json "Round 2 personas" out.md
import json, sys
runs = json.load(open(sys.argv[1])); title = sys.argv[2]
out = [f"# {title}", "", f"{len(runs)} sessions. Raw JSON: `{sys.argv[1].split('/')[-1]}` in the same round folder. Models as reported by the CLI per session.", ""]
for r in runs:
    out.append(f"## {r['case']} · {r['model']} · run {r['run']+1}")
    out.append(f"_models used: {', '.join(r.get('models_used') or [])}_\n")
    for q, a in r["turns"]:
        out.append("**Person:** " + q.replace("\n", "  \n") + "\n")
        out.append("**Nadia:**\n\n" + a + "\n")
    out.append("---\n")
open(sys.argv[3], "w").write("\n".join(out))
