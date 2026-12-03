"""Build data.js for the SAT Practice App from the content modules."""
import importlib, json, random, re, sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE))
_CANDIDATES = [_HERE.parent / "SAT Practice App", _HERE.parent.parent / "practice", _HERE.parent]
OUT = next(p for p in _CANDIDATES if (p / "index.html").exists()) / "data.js"

from sat_vocab import MV
from sat_words import W

def load(name):
    try:
        return importlib.import_module(name).ITEMS
    except ModuleNotFoundError:
        return []

problems = []
rng = random.Random(1600)
NUMERIC = re.compile(r"^\s*[−\-+$(]?\s*[\d.]")
def plain(s): return re.sub(r"<[^>]+>", "", s)
def finish(items, prefix):
    out = []
    for n, it in enumerate(items, 1):
        it = dict(it); it["id"] = f"{prefix}{n:03d}"
        if it["kind"] in ("rw", "mc") and not all(NUMERIC.match(plain(o)) for o in it["opts"]):
            idx = list(range(4)); rng.shuffle(idx)
            it["opts"] = [it["opts"][j] for j in idx]; it["why"] = [it["why"][j] for j in idx]; it["ans"] = [idx.index(it["ans"][0])]
        if it.get("why"):
            corr = [i for i, w in enumerate(it["why"]) if w.startswith("Correct")]
            if corr != it["ans"]:
                problems.append(f"{it['id']}: 'Correct' marks {corr} vs key {it['ans']}")
        if it.get("om"):
            miss = [o for o in it["opts"] if o not in W]
            if miss: problems.append(f"{it['id']}: no meaning for {miss}")
            it["om"] = [[[o, *W[o]] for o in it["opts"]]] if not miss else None
        if it.get("words"):
            miss = [w for w in it["words"] if w not in MV]
            if miss: problems.append(f"{it['id']}: unknown math words {miss}")
            it["words"] = [[w, *MV[w]] for w in it["words"] if w in MV]
        if it["kind"] == "spr":
            vals = []
            for a in it["accept"]:
                try: vals.append(float(Fraction(a)))
                except Exception: problems.append(f"{it['id']}: bad answer {a}")
            it["vals"] = vals
        out.append(it)
    return out

def gen_items(mod, *a):
    try: return importlib.import_module(mod).gen(*a)
    except ModuleNotFoundError: return []
rw = finish(load("rw_1") + load("rw_2") + load("rw_3") + gen_items("rw_gen") + gen_items("rw_wic") + gen_items("rw_quant") + gen_items("rw_ci") + gen_items("rw_ci2") + gen_items("rw_wic2") + gen_items("rw_xt") + gen_items("rw_ci3") + gen_items("rw_wic3") + gen_items("rw_xt2"), "RW")
math = finish(load("math_1") + load("math_2") + gen_items("math_gen"), "M")

# ---------- 10 fixed full-length model tests ----------
NFORMS = 10
SPEC = {"rw": (27, ["Craft and Structure", "Information and Ideas", "Standard English Conventions", "Expression of Ideas"], [8, 7, 7, 5]),
        "math": (22, ["Algebra", "Advanced Math", "Problem-Solving and Data Analysis", "Geometry and Trigonometry"], [8, 7, 4, 3])}
PREF = {"m1": {1: 1.0, 2: 0.0, 3: 1.0}, "easy": {1: 0.0, 2: 0.6, 3: 3.0}, "hard": {1: 3.0, 2: 0.6, 3: 0.0}}
fr_rng = random.Random(10)
def make_forms(pool, sec):
    n, doms, quota = SPEC[sec]; uses = Counter(); forms = []
    for f in range(NFORMS):
        form, used = {}, set()
        for lvl in ("m1", "easy", "hard"):
            ids = []
            for dm, qn in zip(doms, quota):
                cand = [q for q in pool if q["domain"] == dm and q["id"] not in used]
                tgt = {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2, 3]}
                picked, gens = [], Counter()
                def score(q):
                    base = uses[q["id"]] * 40 + PREF[lvl][q["diff"]] + gens[q.get("gen", q["id"])] * 4 + fr_rng.random()
                    if lvl == "m1":  # balanced mix of difficulties in module 1
                        base += abs(Counter(x["diff"] for x in picked)[q["diff"]] - len(picked) / 3) * 0.8
                    if sec == "math":
                        spr_share = sum(x["kind"] == "spr" for x in picked) / max(1, len(picked))
                        base += (spr_share > 0.3) * (q["kind"] == "spr") * 2 + (spr_share < 0.2) * (q["kind"] != "spr") * 0.5
                    return base
                for _ in range(qn):
                    c = [q for q in cand if q not in picked]
                    if not c: break
                    best = min(c, key=score); picked.append(best); gens[best.get("gen", best["id"])] += 1
                picked.sort(key=lambda q: q["diff"]); ids += picked
            if sec == "math": ids.sort(key=lambda q: q["diff"])
            for q in ids: used.add(q["id"]); uses[q["id"]] += 1
            if len(ids) != n: problems.append(f"{sec} form {f + 1} {lvl}: only {len(ids)} questions")
            form[lvl] = [q["id"] for q in ids]
        forms.append(form)
    reused = sum(1 for v in uses.values() if v > 1)
    print(f"{sec}: forms use {len(uses)} distinct items; {reused} items appear in more than one form")
    return forms
fr_rw, fr_m = make_forms(rw, "rw"), make_forms(math, "math")
forms = [{"rw": a, "math": b} for a, b in zip(fr_rw, fr_m)]
for it in rw + math: it.pop("gen", None)
data = dict(rw=rw, math=math, forms=forms, built="2026-12-04")
txt = json.dumps(data, ensure_ascii=False, indent=0)
if chr(0x2014) in txt: problems.append("em-dash found")
OUT.write_text("window.SAT = " + txt + ";\n", encoding="utf-8")
print("R&W", len(rw), dict(Counter(i["domain"] for i in rw)), dict(Counter(i["diff"] for i in rw)))
print("Math", len(math), dict(Counter(i["domain"] for i in math)), dict(Counter(i["kind"] for i in math)), dict(Counter(i["diff"] for i in math)))
print("problems:", problems or "none")
