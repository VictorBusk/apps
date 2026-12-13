"""The salary-after-tax calculation from nettoloen/index.html, ported 1:1 so the generated municipality and salary pages show
exactly what the calculator shows. Keep in step with the calc() function in nettoloen/index.html (verified by scripts/check_salary.js)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RATES = json.load(open(os.path.join(ROOT, "nettoloen/rates.json")))
KOMMUNER = json.load(open(os.path.join(ROOT, "nettoloen/kommuner.json")))

def calc(G, year="2027", kommune=None, pension=4.0, atp=True, church=False, union=0.0, other=0.0):
    """Yearly gross G → dict with net, tax parts (yearly). Mirrors calc(G,i,r,k,y) in the calculator."""
    r = RATES["years"][year]; k = kommune
    x = {"gross": G, "pension": G * pension / 100}
    x["atp"] = min(r["atpMaaned"] * 12, max(0, G - x["pension"])) if atp else 0
    am = max(0, G - x["pension"] - x["atp"]); x["am"] = am * r["amBidrag"] / 100; P = am - x["am"]
    emp = min(G * r["beskaeftigelsesfradrag"] / 100, r["beskaeftigelsesfradragMax"])
    job = min(max(0, G - r["jobfradragBund"]) * r["jobfradrag"] / 100, r["jobfradragMax"])
    x["ded"] = emp + job + min(union, r["fagforeningMax"]) + other
    T = max(0, P - x["ded"]); kom, kir = k["kommune" + year], k["kirke" + year]
    x["kom"] = max(0, T - r["personfradrag"]) * kom / 100
    x["kirke"] = max(0, T - r["personfradrag"]) * kir / 100 if church else 0
    x["bund"] = max(0, P - r["personfradrag"]) * r["bundskat"] / 100
    mr = max(0, min(r["mellemskat"], r["skatteloft"] - kom - r["bundskat"]))
    x["mellem"] = max(0, P - r["mellemskatGraense"]) * mr / 100
    x["top"] = max(0, P - r["topskatGraense"]) * r["topskat"] / 100
    x["toptop"] = max(0, P - r["toptopskatGraense"]) * r["toptopskat"] / 100
    x["tax"] = x["am"] + x["kom"] + x["kirke"] + x["bund"] + x["mellem"] + x["top"] + x["toptop"]
    x["net"] = G - x["pension"] - x["atp"] - x["tax"]
    return x

def monthly_net(monthly_gross, kommune, year="2027", church=False):
    return calc(monthly_gross * 12, year, kommune, church=church)["net"] / 12
