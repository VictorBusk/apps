"""Checks that the web calculator (nettoloen/index.html, via check_salary.js) and scripts/salary.py give the same take-home pay
to the krone for 2 years × 98 municipalities × 7 salary levels × church tax on/off. Run: python3 scripts/check_salary.py"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from salary import calc, KOMMUNER
web = json.loads(subprocess.run(["node", os.path.join(os.path.dirname(__file__), "check_salary.js")], capture_output=True, text=True, check=True).stdout)
py = [calc(G, y, k, church=c, union=3000)["net"] for y in ("2026", "2027") for k in KOMMUNER for G in (120000, 300000, 480000, 720000, 900000, 1200000, 3000000) for c in (False, True)]
worst = max(abs(a - b) for a, b in zip(web, py))
print(f"{len(py)} cases, largest difference {worst:.4f} kr.")
sys.exit(0 if len(web) == len(py) and worst < 0.01 else 1)
