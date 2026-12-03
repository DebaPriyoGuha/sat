"""Parameterized SAT Math generators: every template makes fresh numbers, a worked solution,
why each option is right or wrong, the key concept, common traps and a Bangla explanation.
gen(n_per_template, seed) -> list of items (same format as sat_lib.mc / sat_lib.spr)."""
import math as _m
import random
from fractions import Fraction as F

ALG, ADV, PSD, GEO = "Algebra", "Advanced Math", "Problem-Solving and Data Analysis", "Geometry and Trigonometry"
L = "ABCD"

def fr(x):
    """Pretty number: integers, fractions a/b, minus sign U+2212."""
    x = F(x).limit_denominator(10000)
    s = str(x.numerator if x.denominator == 1 else f"{abs(x.numerator)}/{x.denominator}")
    if x.denominator == 1: s = str(abs(x.numerator))
    return ("−" if x < 0 else "") + s
def acc(x):
    """Accepted SPR strings for value x."""
    x = F(x).limit_denominator(10000)
    out = [str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"]
    if x.denominator != 1:
        d = float(x)
        for k in (4, 3):
            t = f"{d:.{k}f}".rstrip("0")
            if t not in out: out.append(t)
    return out
def term(c, v="x", first=False):
    c = F(c)
    if c == 0: return ""
    sign = "−" if c < 0 else ("" if first else "+")
    a = abs(c); co = "" if (a == 1 and v) else fr(a)
    return (f"{sign} " if not first else sign) + co + v + ("" if first else "") if not first else sign + co + v
def poly(*cs, v="x"):
    """poly(a, b, c) -> 'ax² + bx + c' (highest power first)."""
    n = len(cs) - 1; parts = []
    for i, c in enumerate(cs):
        p = n - i
        if F(c) == 0: continue
        var = "" if p == 0 else (v if p == 1 else f"{v}<sup>{p}</sup>")
        a = abs(F(c)); co = fr(a) if (a != 1 or p == 0) else ""
        s = co + var
        if not parts: parts.append(("−" if F(c) < 0 else "") + s)
        else: parts.append(("− " if F(c) < 0 else "+ ") + s)
    return " ".join(parts) or "0"

def mcq(diff, dom, skill, q, right, wrongs, solve, expl, bn, concept, traps=None, words=None, unit=""):
    """right: value; wrongs: list of (value, reason). Options are numbers sorted ascending (SAT style)."""
    seen, opts = {fr(right)}, [(right, "Correct: " + solve.split(".")[0].replace("<b>", "").replace("</b>", "") + ".")]
    for v, why in wrongs:
        if fr(v) in seen: continue
        seen.add(fr(v)); opts.append((v, why))
        if len(opts) == 4: break
    k = 1
    while len(opts) < 4:
        v = F(right) + k * (1 if F(right) >= 0 else -1) * max(1, abs(F(right)) // 4 or 1)
        if fr(v) not in seen: seen.add(fr(v)); opts.append((v, "A computation slip; check each step."))
        k += 1
    opts.sort(key=lambda t: F(t[0]))
    d = dict(kind="mc", diff=diff, domain=dom, skill=skill, q=q, opts=[fr(v) + unit for v, _ in opts],
             ans=[[fr(v) for v, _ in opts].index(fr(right))], solve=solve, expl=expl, bn=bn, why=[w for _, w in opts], concept=concept)
    if traps: d["traps"] = traps
    if words: d["words"] = words
    return d
def mct(diff, dom, skill, q, right, wrongs, solve, expl, bn, concept, traps=None, words=None):
    """Text options (shuffled later by the build). wrongs: list of (text, reason)."""
    d = dict(kind="mc", diff=diff, domain=dom, skill=skill, q=q, opts=[right] + [w for w, _ in wrongs], ans=[0],
             solve=solve, expl=expl, bn=bn, why=["Correct: this matches the work above."] + [r for _, r in wrongs], concept=concept)
    if traps: d["traps"] = traps
    if words: d["words"] = words
    return d
def sp(diff, dom, skill, q, val, solve, expl, bn, concept, traps=None, words=None):
    d = dict(kind="spr", diff=diff, domain=dom, skill=skill, q=q, accept=acc(val), solve=solve, expl=expl, bn=bn, concept=concept)
    if traps: d["traps"] = traps
    if words: d["words"] = words
    return d

S_L1, S_LF, S_L2, S_SY, S_IN = ("Linear equations in one variable", "Linear functions", "Linear equations in two variables",
                               "Systems of two linear equations in two variables", "Linear inequalities in one or two variables")
S_EQ, S_NL, S_NF = "Equivalent expressions", "Nonlinear equations in one variable and systems of equations in two variables", "Nonlinear functions"
S_RT, S_PC, S_1V, S_2V, S_PR, S_IF = ("Ratios, rates, proportional relationships, and units", "Percentages",
    "One-variable data: distributions and measures of center and spread", "Two-variable data: models and scatterplots",
    "Probability and conditional probability", "Inference from sample statistics and margin of error")
S_AV, S_LA, S_RT2, S_CI = "Area and volume", "Lines, angles, and triangles", "Right triangles and trigonometry", "Circles"

# ======================= ALGEBRA =======================
def t_lin1(r):
    a, x = r.randint(2, 9), r.randint(-6, 12); b = r.randint(-15, 15); c = a * x + b
    q = f"If {poly(a, b)} = {fr(c)}, what is the value of x?"
    solve = f"Subtract {fr(b)} from both sides: {a}x = {fr(c - b)}. Divide by {a}: <b>x = {fr(x)}</b>."
    return mcq(1, ALG, S_L1, q, x, [(F(c + b, a), "Added b instead of subtracting it."), (c - b, f"Forgot to divide by {a}."), (F(c, a), "Ignored the constant term.")],
               solve, "Undo operations in reverse order: first the + or −, then the multiplication.",
               f"{poly(a, b)} = {fr(c)} থেকে দুই পাশে {fr(b)} বাদ দিয়ে {a} দিয়ে ভাগ করলে x = {fr(x)}।",
               "To solve a linear equation, do the same operation to both sides until x is alone.", "Sign errors when moving a negative constant.", ["equation", "solution"])
def t_lin2(r):
    while True:
        a, c = r.randint(2, 9), r.randint(1, 8)
        if a != c: break
    x = r.randint(-8, 10); b = r.randint(-6, 6); d = a * (x + b) - c * x
    q = f"What value of x satisfies the equation {a}(x {'+' if b >= 0 else '−'} {abs(b)}) = {poly(c, d)}?"
    solve = f"Distribute: {poly(a, a * b)} = {poly(c, d)}. Collect x terms: {a - c}x = {fr(d - a * b)}. So <b>x = {fr(x)}</b>."
    return sp(2, ALG, S_L1, q, x, solve, "Distribute first, then move all x terms to one side.",
              f"বন্ধনী খুলে x যুক্ত পদ এক পাশে আনুন: {a - c}x = {fr(d - a * b)}, তাই x = {fr(x)}।",
              "Distributive property: a(x + b) = ax + ab. Multiply every term inside the parentheses.",
              f"Writing {a}x + {b} instead of {a}x + {a * b} (forgetting to multiply b by {a}).", ["equation", "coefficient"])
def t_nosol(r):
    a, b, c = r.randint(2, 9), r.randint(1, 9), r.randint(1, 9)
    while c == a * b: c = r.randint(1, 30)
    q = f"In the equation {a}(x + {b}) = kx + {c}, k is a constant. For what value of k does the equation have <b>no solution</b>?"
    solve = f"Left side is {a}x + {a * b}. No solution means the x terms match but the constants do not: k = {a}, and {a * b} ≠ {c}. So <b>k = {a}</b>."
    return sp(3, ALG, S_L1, q, a, solve, "A linear equation has no solution when both sides have the same slope (x-coefficient) but different constants.",
              f"বাম পাশ {a}x + {a * b}। কোনো সমাধান না থাকতে হলে x এর সহগ সমান কিন্তু ধ্রুবক ভিন্ন: k = {a}।",
              "Same x-coefficient + different constants → no solution. Same coefficient + same constant → infinitely many solutions. Different coefficients → exactly one solution.",
              "Solving for x and getting stuck; instead compare coefficients.", ["coefficient", "constant", "solution"])
def t_cost(r):
    f0, rate, h = r.randint(3, 12) * 5, r.randint(4, 15) * 2, r.randint(3, 9)
    thing = r.choice([("a plumber", "hour", "hours"), ("a bike rental shop", "hour", "hours"), ("a taxi", "mile", "miles")])
    q = f"The total charge, in dollars, of {thing[0]} for x {thing[2]} is given by C(x) = {rate}x + {f0}. What is the total charge, in dollars, for {h} {thing[2]}?"
    v = rate * h + f0
    solve = f"Substitute x = {h}: C({h}) = {rate}({h}) + {f0} = {rate * h} + {f0} = <b>{v}</b>."
    return mcq(1, ALG, S_LF, q, v, [(rate * h, f"Forgot the fixed fee of {f0}."), ((rate + f0) * h, "Multiplied the fixed fee by the number of units too."), (rate + f0 + h, "Added instead of multiplying.")],
               solve, f"In C(x) = mx + b, m = {rate} is the cost per {thing[1]} (slope) and b = {f0} is the fixed fee (intercept).",
               f"C(x) = {rate}x + {f0} এ x = {h} বসালে খরচ {v} ডলার। {rate} = প্রতি এককের খরচ, {f0} = নির্দিষ্ট ফি।",
               "In a linear model y = mx + b: m is the rate (change per unit) and b is the starting value.", None, ["linear", "slope", "intercept"])
def t_slope_meaning(r):
    m, b = r.randint(2, 9) * 5, r.randint(20, 90) * 10
    ctx = r.choice([("the amount of money, in dollars, in Rafi's savings account", "weeks after he opened it", "week"),
                    ("the number of liters of water in a tank", "minutes after a pump was turned on", "minute")])
    q = f"The equation y = {m}x + {b} models {ctx[0]} x {ctx[1]}. What is the best interpretation of {m} in this context?"
    return mct(1, ALG, S_LF, q, f"The amount increases by {m} each {ctx[2]}.",
               [(f"The starting amount is {m}.", f"The starting amount is the y-intercept, {b}."),
                (f"The amount after {m} {ctx[2]}s is {b}.", "This mixes up the roles of the two numbers."),
                (f"The amount decreases by {m} each {ctx[2]}.", "The slope is positive, so the amount increases.")],
               f"{m} is the coefficient of x (the slope), so it is the change in y for each 1-unit increase in x.",
               "Slope = rate of change; y-intercept = value when x = 0.",
               f"y = {m}x + {b} এ {m} হলো ঢাল: প্রতি {ctx[2]} এ পরিমাণ {m} করে বাড়ে। {b} হলো শুরুর পরিমাণ।",
               "Slope = change per one unit of x. Intercept = starting value (x = 0).", None, ["slope", "intercept"])
def t_twopoints(r):
    m = F(r.choice([-3, -2, -1, 1, 2, 3, 4, 5]), r.choice([1, 1, 2])); b = r.randint(-9, 9)
    x1, x2 = r.sample(range(-4, 7), 2); x3 = r.choice([v for v in range(-6, 12) if v not in (x1, x2)])
    f = lambda x: m * x + b
    if F(f(x1)).denominator != 1 or F(f(x2)).denominator != 1: return t_twopoints(r)
    q = f"For the linear function f, f({x1}) = {fr(f(x1))} and f({x2}) = {fr(f(x2))}. What is the value of f({x3})?"
    solve = f"Slope = ({fr(f(x2))} − ({fr(f(x1))})) ÷ ({x2} − ({x1})) = {fr(m)}. Intercept: b = f({x1}) − {fr(m)}·{x1} = {fr(b)}. So f({x3}) = {fr(m)}({x3}) + {fr(b)} = <b>{fr(f(x3))}</b>."
    return sp(2, ALG, S_LF, q, f(x3), solve, "Two points fix a line: find the slope first, then the intercept.",
              f"দুটি বিন্দু থেকে ঢাল {fr(m)} ও ছেদক {fr(b)} বের করে f({x3}) = {fr(f(x3))}।",
              "Slope m = (y₂ − y₁)/(x₂ − x₁). Then use one point to find b in f(x) = mx + b.", "Subtracting the x-values in the opposite order from the y-values.", ["slope", "intercept", "function"])
def t_perp(r):
    a, b = r.choice([(2, 3), (3, 4), (1, 2), (4, 5), (2, 5), (3, 2), (5, 2)]); c = r.randint(-9, 9)
    q = f"Line ℓ is defined by {'' if a == 1 else a}x + {b}y = {fr(c)}. Line k is perpendicular to line ℓ. What is the slope of line k?"
    s = F(-a, b); p = -1 / s
    solve = f"Rewrite ℓ: y = −({a}/{b})x + {fr(F(c, b))}, so slope of ℓ = {fr(s)}. Perpendicular slope is the negative reciprocal: <b>{fr(p)}</b>."
    return mcq(2, ALG, S_L2, q, p, [(s, "This is the slope of ℓ itself (a parallel line)."), (-p, "Took the reciprocal but forgot to change the sign."), (1 / p * -1 * -1 if False else F(a, b), "Used a/b without solving for y correctly.")],
               solve, "Perpendicular slopes multiply to −1.", f"ℓ এর ঢাল {fr(s)}; লম্ব রেখার ঢাল ঋণাত্মক বিপরীত: {fr(p)}।",
               "For Ax + By = C, slope = −A/B. Perpendicular lines: m₁·m₂ = −1. Parallel lines: equal slopes.", None, ["perpendicular", "slope", "parallel"])
def t_sys(r):
    x, y = r.randint(-5, 9), r.randint(-5, 9)
    a1, b1, a2, b2 = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5), r.randint(-5, -1)
    if a1 * b2 - a2 * b1 == 0: return t_sys(r)
    c1, c2 = a1 * x + b1 * y, a2 * x + b2 * y
    ask = r.choice(["x", "y", "x + y"]); v = {"x": x, "y": y, "x + y": x + y}[ask]
    def side(A, B): return (f"{'' if A == 1 else A}x " + ("+ " if B > 0 else "− ") + f"{'' if abs(B) == 1 else abs(B)}y")
    q = f"{side(a1, b1)} = {fr(c1)}<br>{side(a2, b2)} = {fr(c2)}<br>The solution to the given system of equations is (x, y). What is the value of {ask}?"
    solve = f"Eliminate one variable (multiply and add the equations). The solution is x = {x}, y = {y}, so {ask} = <b>{v}</b>. Check: {a1}({x}) + {b1}({y}) = {c1} ✓."
    return sp(2, ALG, S_SY, q, v, solve, "Use elimination: make the coefficients of one variable opposites, then add.",
              f"অপনয়ন পদ্ধতিতে সমাধান x = {x}, y = {y}; তাই {ask} = {v}।",
              "A system's solution is the point where both lines meet. Check your answer in BOTH equations.", "Stopping after finding x when the question asks for y or x + y.", ["system of equations", "solution"])
def t_tickets(r):
    pa, pc = r.randint(8, 15), r.randint(3, 7); A, C = r.randint(20, 80), r.randint(20, 80); n, tot = A + C, pa * A + pc * C
    ev = r.choice(["a school play", "a science fair", "a football match", "a museum night"])
    q = f"Tickets for {ev} cost ${pa} for adults and ${pc} for children. A total of {n} tickets were sold for ${tot}. How many adult tickets were sold?"
    solve = f"a + c = {n} and {pa}a + {pc}c = {tot}. Substitute c = {n} − a: {pa}a + {pc}({n} − a) = {tot} → {pa - pc}a = {tot - pc * n} → <b>a = {A}</b>."
    return mcq(2, ALG, S_SY, q, A, [(C, "This is the number of child tickets."), (n // 2, "Assumed equal numbers of each."), (tot // pa, "Assumed all tickets were adult tickets.")],
               solve, "Two unknowns need two equations: one for the count, one for the money.",
               f"দুটি সমীকরণ: a + c = {n}, {pa}a + {pc}c = {tot}। সমাধানে প্রাপ্তবয়স্ক টিকিট {A}।",
               "Word problems: let a variable stand for each unknown, write one equation per fact.", None, ["system of equations"])
def t_inf(r):
    a, b, c = r.randint(2, 6), r.randint(2, 7), r.randint(1, 9); k = r.randint(2, 4)
    q = f"{a}x + {b}y = {c}<br>{a * k}x + ny = {c * k}<br>In the given system, n is a constant. If the system has <b>infinitely many solutions</b>, what is the value of n?"
    solve = f"Infinitely many solutions means the second equation is the first one multiplied by a number. {a * k} = {k}·{a} and {c * k} = {k}·{c}, so n = {k}·{b} = <b>{k * b}</b>."
    return sp(3, ALG, S_SY, q, k * b, solve, "Same line twice → infinitely many solutions.",
              f"অসীম সমাধান মানে দ্বিতীয় সমীকরণ প্রথমটির {k} গুণ; তাই n = {k * b}।",
              "Two equations describe the SAME line when every coefficient and the constant have the same ratio.", "Making only the x coefficients match and forgetting the constants.", ["system of equations", "constant"])
def t_ineq(r):
    a, b = r.randint(2, 7), r.randint(-10, 10); c = r.randint(5, 40)
    q = f"What is the greatest integer x that satisfies {poly(a, b)} < {c}?"
    lim = F(c - b, a); g = _m.ceil(lim) - 1
    solve = f"{a}x < {c - b} → x < {fr(lim)}. The greatest integer less than {fr(lim)} is <b>{g}</b>."
    return sp(2, ALG, S_IN, q, g, solve, "Solve like an equation, then think about which integers fit.",
              f"{a}x < {c - b} থেকে x < {fr(lim)}; এর চেয়ে ছোট সবচেয়ে বড় পূর্ণসংখ্যা {g}।",
              "Solve inequalities like equations, but flip the sign when you multiply or divide by a negative number.",
              "If x < 5 exactly, 5 itself is NOT allowed (strict inequality).", ["inequality", "integer"])
def t_budget(r):
    fee, per, budget = r.randint(10, 40), r.randint(3, 9), r.randint(80, 200)
    q = f"A gym charges a one-time fee of ${fee} plus ${per} per class. Nadia can spend at most ${budget}. What is the maximum number of classes she can take?"
    g = (budget - fee) // per
    solve = f"{fee} + {per}c ≤ {budget} → c ≤ {fr(F(budget - fee, per))}. Classes are whole numbers, so <b>{g}</b>."
    return mcq(2, ALG, S_IN, q, g, [(budget // per, "Forgot the one-time fee."), (g + 1, "Rounded up; that would go over budget."), ((budget + fee) // per, "Added the fee instead of subtracting.")],
               solve, "'At most' means ≤. Round DOWN when the answer must stay within a limit.",
               f"{fee} + {per}c ≤ {budget}; c ≤ {fr(F(budget - fee, per))}; সর্বোচ্চ {g} টি ক্লাস।",
               "Translate words: 'at most' ≤, 'at least' ≥, 'more than' >, 'fewer than' <.", None, ["inequality"])

# ======================= ADVANCED MATH =======================
def t_expand(r):
    a, b, c, d = r.randint(1, 6), r.randint(-7, 7), r.randint(1, 6), r.randint(-7, 7)
    if b == 0 or d == 0: return t_expand(r)
    q = f"The expression ({poly(a, b)})({poly(c, d)}) is equivalent to px<sup>2</sup> + qx + s, where p, q and s are constants. What is the value of q?"
    v = a * d + b * c
    solve = f"Outer + inner: ({a})({d}) + ({b})({c}) = {a * d} + {b * c} = <b>{v}</b>."
    return mcq(2, ADV, S_EQ, q, v, [(a * c, "That is p, the x² coefficient."), (b * d, "That is s, the constant."), (b + d, "Added the constants instead of multiplying outer and inner terms.")],
               solve, "FOIL: First, Outer, Inner, Last. The x term comes from Outer + Inner.",
               f"x এর সহগ = বাইরের গুণফল + ভিতরের গুণফল = {v}।", "(ax + b)(cx + d) = acx² + (ad + bc)x + bd.", None, ["coefficient", "expression", "quadratic"])
def t_dos(r):
    a, k = r.randint(2, 9), r.randint(2, 11)
    q = f"Which expression is equivalent to {a * a}x<sup>2</sup> − {k * k}?"
    right = f"({a}x − {k})({a}x + {k})"
    return mct(1, ADV, S_EQ, q, right, [(f"({a}x − {k})<sup>2</sup>", f"That expands to {a * a}x² − {2 * a * k}x + {k * k}."),
               (f"({a * a}x − {k})({a * a}x + {k})", f"That gives {a ** 4}x², not {a * a}x²."), (f"({a}x + {k})<sup>2</sup>", "A square of a sum has a +2abx term.")],
               f"{a * a}x² = ({a}x)² and {k * k} = {k}². Difference of squares: A² − B² = (A − B)(A + B).", "Spot perfect squares: 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, ...",
               f"{a * a}x² − {k * k} = ({a}x)² − {k}² = ({a}x − {k})({a}x + {k})।", "Difference of squares: A² − B² = (A − B)(A + B).", None, ["expression", "factor"])
def t_quad(r):
    p, s = r.randint(1, 9), r.randint(-9, -1)
    b, c = -(p + s), p * s
    ask = r.choice(["positive solution", "sum of the solutions"])
    q = f"What is the {ask} of the equation {poly(1, b, c)} = 0?"
    v = p if ask == "positive solution" else p + s
    solve = f"Factor: (x − {p})(x + {abs(s)}) = 0, so x = {p} or x = {s}. The {ask} is <b>{v}</b>."
    return sp(2, ADV, S_NL, q, v, solve, "Find two numbers that multiply to c and add to b.",
              f"উৎপাদকে বিশ্লেষণ: (x − {p})(x + {abs(s)}) = 0; মূল {p} ও {s}।",
              "For x² + bx + c = 0: sum of roots = −b, product of roots = c.", "Sign errors: (x − 3) = 0 gives x = +3.", ["quadratic", "root (zero)", "factor"])
def t_disc(r):
    m = r.randint(1, 6); b = 2 * m * r.choice([1, 2])
    a = F(b * b, 4 * m * m)
    q = f"In the equation kx<sup>2</sup> + {b}x + {m * m} = 0, k is a constant. If the equation has exactly one real solution, what is the value of k?"
    k = F(b * b, 4 * m * m)
    solve = f"Exactly one solution means the discriminant is 0: {b}² − 4·k·{m * m} = 0 → {b * b} = {4 * m * m}k → <b>k = {fr(k)}</b>."
    return sp(3, ADV, S_NL, q, k, solve, "Discriminant b² − 4ac: positive → 2 real solutions, zero → 1, negative → 0.",
              f"ঠিক একটি সমাধান মানে নিশ্চায়ক শূন্য: {b * b} − {4 * m * m}k = 0, তাই k = {fr(k)}।",
              "For ax² + bx + c = 0, the discriminant is b² − 4ac.", "Using b instead of b² in the formula.", ["discriminant", "quadratic", "constant"])
def t_expo(r):
    a, pct, t = r.randint(2, 9) * 100, r.choice([5, 10, 20, 25, 50]), r.randint(2, 3)
    grow = r.random() < 0.6
    fac = F(100 + pct, 100) if grow else F(100 - pct, 100)
    q = f"The function f(t) = {a}({fr(fac) if fac.denominator != 1 else fac}){'' if True else ''}<sup>t</sup> gives the value of an investment, in dollars, t years after it was bought. What is f({t})?".replace(f"({fr(fac)})", f"({float(fac):g})")
    v = a * fac ** t
    solve = f"f({t}) = {a}·({float(fac):g})<sup>{t}</sup> = {a}·{float(fac ** t):g} = <b>{float(v):g}</b>."
    return mcq(2, ADV, S_NF, q, v, [(a + a * F(pct, 100) * t * (1 if grow else -1), "Used simple (linear) change instead of compounding."), (a * fac * t, "Multiplied by t instead of raising to the power t."), (a * fac, "Only applied one year.")],
               solve, f"Each year the value is multiplied by {float(fac):g}, which is a {pct}% {'increase' if grow else 'decrease'}.",
               f"প্রতি বছর মান {float(fac):g} দিয়ে গুণ হয় ({pct}% {'বৃদ্ধি' if grow else 'হ্রাস'}); f({t}) = {float(v):g}।",
               "f(t) = a·bᵗ: a is the starting value; b > 1 means growth by (b − 1)·100%, b < 1 means decay by (1 − b)·100%.", None, ["exponential growth" if grow else "exponential decay", "function"])
def t_halflife(r):
    m0, h = r.choice([80, 160, 240, 320, 400, 640]), r.choice([3, 5, 6, 8, 12]); n = r.randint(2, 4)
    q = f"A substance has a half-life of {h} hours: every {h} hours, half of it decays. A sample starts with {m0} grams. How many grams remain after {h * n} hours?"
    v = F(m0, 2 ** n)
    solve = f"{h * n} hours = {n} half-lives. {m0} × (1/2)<sup>{n}</sup> = <b>{fr(v)}</b> grams."
    return mcq(2, ADV, S_NF, q, v, [(m0 - m0 // 2 * n if m0 - m0 // 2 * n > 0 else F(m0, 2 * n), "Treated the decay as linear."), (F(m0, 2 * n), "Divided by 2n instead of 2ⁿ."), (F(m0, 2 ** (n - 1)), "Counted one half-life too few.")],
               solve, "Count how many half-lives fit in the time, then halve that many times.",
               f"{h * n} ঘণ্টা = {n} টি অর্ধায়ু; অবশিষ্ট = {m0} × (1/2)^{n} = {fr(v)} গ্রাম।", "Half-life model: amount = start × (1/2)^(t/h).", None, ["exponential decay"])
def t_vertex(r):
    h, k, a = r.randint(-6, 6), r.randint(-9, 9), r.randint(1, 3)
    b, c = -2 * a * h, a * h * h + k
    q = f"The function g is defined by g(x) = {poly(a, b, c)}. What is the minimum value of g(x)?"
    solve = f"Vertex x = −b/(2a) = {fr(F(-b, 2 * a))} = {h}. g({h}) = <b>{k}</b>. (Or complete the square: g(x) = {a if a > 1 else ''}(x − ({h}))² + {k}.)"
    return sp(3, ADV, S_NF, q, k, solve, "The minimum of an upward parabola is at its vertex.",
              f"শীর্ষবিন্দুর x = −b/2a = {h}; g({h}) = {k}, এটিই ক্ষুদ্রতম মান।",
              "For y = ax² + bx + c with a > 0, the minimum is at x = −b/(2a). Vertex form a(x − h)² + k shows the vertex (h, k).", "Giving the x-value of the vertex instead of the minimum y-value.", ["vertex", "quadratic", "function"])
def t_comp(r):
    a, b, c, d = r.randint(2, 5), r.randint(-5, 5), r.randint(1, 3), r.randint(-4, 4); x = r.randint(-3, 4)
    q = f"f(x) = {poly(a, b)} and g(x) = {poly(c, 0, d)}. What is the value of f(g({x}))?"
    gx = c * x * x + d; v = a * gx + b
    solve = f"Inside first: g({x}) = {c}({x})² + ({d}) = {gx}. Then f({gx}) = {a}({gx}) + ({b}) = <b>{v}</b>."
    return mcq(2, ADV, S_NF, q, v, [(c * (a * x + b) ** 2 + d, "Computed g(f(x)) instead."), (gx, "Stopped after g."), (a * x + b + gx, "Added f and g instead of composing.")],
               solve, "f(g(x)): work from the inside out.", f"আগে g({x}) = {gx}, তারপর f({gx}) = {v}।", "Composition f(g(x)) means: put g's output into f.", None, ["function"])
def t_radical(r):
    x = r.randint(2, 9); b = r.randint(1, 6); a = (x - b) ** 2 - x
    if x - b <= 0: return t_radical(r)
    q = f"What is the solution to √(x {'+' if a >= 0 else '−'} {abs(a)}) = x − {b}?"
    other = None
    # (x-b)^2 = x + a -> x^2 - (2b+1)x + b^2 - a = 0 ; roots x and other
    other = (2 * b + 1) - x
    solve = f"Square both sides: x {'+' if a >= 0 else '−'} {abs(a)} = (x − {b})². This gives x² − {2 * b + 1}x + {b * b - a} = 0, so x = {x} or x = {other}. Check: x = {other} makes x − {b} = {other - b} < 0, impossible for a square root. So <b>x = {x}</b>."
    if other - b >= 0: return t_radical(r)
    return sp(3, ADV, S_NL, q, x, solve, "Squaring can create extra (extraneous) solutions, so always check.",
              f"বর্গ করলে দুটি মান আসে ({x} ও {other}); {other} বসালে ডান পাশ ঋণাত্মক হয়, তাই বাদ। উত্তর x = {x}।",
              "A square root is never negative. After squaring, substitute every candidate back into the ORIGINAL equation.", f"Keeping x = {other}, the extraneous root.", ["square root", "solution"])
def t_exprule(r):
    a, b, c = r.randint(2, 6), r.randint(2, 5), r.randint(1, 9)
    q = f"If (x<sup>{a}</sup>)<sup>{b}</sup> ÷ x<sup>{c}</sup> = x<sup>n</sup> for all x > 0, what is the value of n?"
    v = a * b - c
    solve = f"Power of a power multiplies: x<sup>{a * b}</sup>. Division subtracts: {a * b} − {c} = <b>{v}</b>."
    return mcq(1, ADV, S_EQ, q, v, [(a + b - c, "Added exponents for a power of a power."), (F(a * b, c), "Divided the exponents."), (a * b + c, "Added instead of subtracting for division.")],
               solve, "(xᵃ)ᵇ = xᵃᵇ; xᵐ ÷ xⁿ = xᵐ⁻ⁿ; xᵐ·xⁿ = xᵐ⁺ⁿ.", f"(x^{a})^{b} = x^{a * b}; ভাগে ঘাত বিয়োগ: {a * b} − {c} = {v}।",
               "Exponent rules: multiply → add powers; divide → subtract; power of power → multiply.", None, ["exponent"])
def t_nlsys(r):
    p, s = r.randint(1, 6), r.randint(-6, -1); m, k = p + s, -p * s
    q = f"y = x<sup>2</sup><br>y = {poly(m, k)}<br>The graphs of the equations intersect at two points. What is the sum of the x-coordinates of the two points?"
    solve = f"Set equal: x² = {poly(m, k)} → {poly(1, -m, -k)} = 0 → (x − {p})(x + {abs(s)}) = 0. x = {p}, {s}. Sum = <b>{m}</b>."
    return sp(3, ADV, S_NL, q, m, solve, "Intersection points satisfy both equations: set the two expressions for y equal.",
              f"x² = {poly(m, k)} সমাধান করে x = {p} ও {s}; যোগফল {m}।", "Sum of roots of x² − mx − k = 0 is m (no need to solve fully).", None, ["system of equations", "quadratic", "root (zero)"])

# ======================= PROBLEM-SOLVING AND DATA ANALYSIS =======================
def t_speed(r):
    kmh = r.choice([18, 36, 54, 72, 90, 108])
    q = f"A cheetah runs at {kmh} kilometers per hour. What is this speed in meters per second? (1 kilometer = 1,000 meters)"
    v = F(kmh * 1000, 3600)
    solve = f"{kmh} km/h × 1000 m/km ÷ 3600 s/h = <b>{fr(v)}</b> m/s."
    return mcq(1, PSD, S_RT, q, v, [(kmh * 1000, "Did not convert hours to seconds."), (F(kmh * 3600, 1000), "Multiplied and divided the wrong way."), (F(kmh, 60), "Converted hours to minutes only.")],
               solve, "Write units as fractions and cancel them.", f"{kmh} কিমি/ঘণ্টা = {kmh} × 1000 ÷ 3600 = {fr(v)} মিটার/সেকেন্ড।",
               "Unit conversion: multiply by fractions equal to 1 (like 1000 m / 1 km) so unwanted units cancel.", None, ["rate", "unit rate"])
def t_upd(r):
    a, b = r.choice([10, 20, 25, 30, 40, 50]), r.choice([10, 20, 25, 30, 40, 50])
    q = f"The price of a jacket was increased by {a}%. Later, the new price was decreased by {b}%. The final price is what percent of the original price?"
    v = F(100 + a, 100) * F(100 - b, 100) * 100
    solve = f"Multiply the factors: {1 + a / 100:g} × {1 - b / 100:g} = {float(v / 100):g}. Final = <b>{fr(v)}%</b> of the original."
    return mcq(3, PSD, S_PC, q, v, [(100 + a - b, "Added and subtracted percents directly; percents of different bases cannot be added."), (100, "Assumed the changes cancel."), (100 - a + b, "Applied the changes in the wrong direction.")],
               solve, "Brain teaser: +20% then −20% is NOT back to 100%. The second percent is taken of a bigger number.", f"গুণক গুণ করুন: {1 + a / 100:g} × {1 - b / 100:g}; চূড়ান্ত দাম মূল দামের {fr(v)}%।",
               "Successive percent changes multiply: new = old × (1 + p)(1 − q).", "Adding percent changes.", ["percent"], unit="%")
def t_pct_of(r):
    p, w = r.choice([12, 15, 18, 24, 35, 40, 45, 60, 75]), r.choice([20, 40, 60, 80, 120, 200, 240])
    v = F(p * w, 100)
    q = f"What is {p}% of {w}?"
    return sp(1, PSD, S_PC, q, v, f"{p}% of {w} = {p}/100 × {w} = <b>{fr(v)}</b>.", "Percent means 'per hundred'.",
              f"{w} এর {p}% = {p}/100 × {w} = {fr(v)}।", "p% of N = (p/100)·N.", None, ["percent"])
def t_pct_rev(r):
    p, orig = r.choice([10, 20, 25, 40, 50]), r.choice([40, 60, 80, 120, 160, 200])
    new = orig * (100 + p) // 100
    q = f"After a {p}% increase, the population of a town is {new * 100}. What was the population before the increase?"
    return mcq(2, PSD, S_PC, q, orig * 100, [(new * 100 * (100 - p) // 100, f"Took {p}% off the new number; the {p}% is of the OLD number."), (new * 100 - p * 100, "Subtracted the percent as a number."), (new * 100 * (100 + p) // 100, "Increased again.")],
               f"new = old × {1 + p / 100:g}, so old = {new * 100} ÷ {1 + p / 100:g} = <b>{orig * 100}</b>.", "Reverse percent: divide by the multiplier.",
               f"নতুন = পুরোনো × {1 + p / 100:g}; তাই পুরোনো = {new * 100} ÷ {1 + p / 100:g} = {orig * 100}।",
               "To undo a p% increase, divide by (1 + p/100), not subtract p%.", "Subtracting p% from the new value.", ["percent"])
def t_mean_missing(r):
    n = r.randint(4, 7); vals = [r.randint(50, 95) for _ in range(n)]; target = r.randint(70, 90)
    miss = target * (n + 1) - sum(vals)
    if not 0 < miss <= 100: return t_mean_missing(r)
    q = f"Mina's scores on {n} tests were {', '.join(map(str, vals))}. What score does she need on the next test so that the mean of all {n + 1} scores is {target}?"
    solve = f"Needed total = {target} × {n + 1} = {target * (n + 1)}. Current total = {sum(vals)}. Score = <b>{miss}</b>."
    return sp(2, PSD, S_1V, q, miss, solve, "Mean × count = total: work with totals, not with means.",
              f"মোট প্রয়োজন {target * (n + 1)}, বর্তমান মোট {sum(vals)}; তাই প্রয়োজন {miss}।", "Sum = mean × number of values.", "Averaging the current mean with the target.", ["average (arithmetic mean)"])
def t_median_change(r):
    vals = sorted(r.sample(range(10, 60), 7)); big = vals[-1] + r.randint(30, 90)
    q = f"A data set has 7 values: {', '.join(map(str, vals))}. The largest value is replaced with {big}. Which statement is true?"
    return mct(2, PSD, S_1V, q, "The mean increases, and the median stays the same.",
               [("The mean and the median both increase.", "The middle value (4th) does not move."), ("The median increases, and the mean stays the same.", "The total grows, so the mean must grow."), ("Neither the mean nor the median changes.", "The sum changes, so the mean changes.")],
               f"Median = 4th value = {vals[3]}, unchanged. The sum grows by {big - vals[-1]}, so the mean rises by {fr(F(big - vals[-1], 7))}.",
               "Outliers pull the mean but not the median.", "সবচেয়ে বড় মান বাড়ালে গড় বাড়ে কিন্তু মধ্যমা (মাঝের মান) একই থাকে।",
               "The median depends only on the middle position; the mean depends on every value.", None, ["average (arithmetic mean)", "median"])
def t_prob_table(r):
    a, b, c, d = [r.randint(8, 40) for _ in range(4)]
    q = (f"<table class=\"data\"><tr><th></th><th>Likes math</th><th>Does not</th></tr><tr><td>Grade 9</td><td>{a}</td><td>{b}</td></tr><tr><td>Grade 10</td><td>{c}</td><td>{d}</td></tr></table>"
         f"A student is chosen at random from those who like math. What is the probability that the student is in grade 10?")
    v = F(c, a + c)
    solve = f"Given 'likes math', the group is {a} + {c} = {a + c}. Grade 10 among them: {c}. Probability = <b>{fr(v)}</b>."
    return mcq(2, PSD, S_PR, q, v, [(F(c, a + b + c + d), "Used the whole table as the group."), (F(c, c + d), "Used grade 10 as the group (reverse condition)."), (F(a, a + c), "That is grade 9.")],
               solve, "'Chosen from those who...' tells you the group (denominator).", f"শর্ত: অংক পছন্দ করে এমন {a + c} জন; তাদের মধ্যে দশম শ্রেণি {c}; সম্ভাবনা {fr(v)}।",
               "Conditional probability P(A | B) = (number in A and B) / (number in B).", "Using the grand total as the denominator.", ["probability"])
def t_bestfit(r):
    m, b, x = F(r.randint(5, 30), 10), r.randint(2, 40), r.randint(5, 20)
    q = f"A scatterplot shows the relationship between hours studied, x, and test score, y, for 30 students. The line of best fit is y = {float(m):g}x + {b}. According to the line, what is the predicted score for a student who studied {x} hours?"
    v = m * x + b
    return mcq(1, PSD, S_2V, q, v, [(m * x, "Forgot the intercept."), (b + x, "Ignored the slope."), (m + b + x, "Added instead of multiplying.")],
               f"y = {float(m):g}({x}) + {b} = <b>{float(v):g}</b>.", "A line of best fit gives PREDICTED values, not exact data.",
               f"y = {float(m):g}({x}) + {b} = {float(v):g}; এটি অনুমিত মান।", "Use the model equation to predict; real data points may be above or below the line.", None, ["line of best fit", "scatterplot"])
def t_moe(r):
    p, e, n = r.randint(35, 70), r.choice([2, 3, 4, 5]), r.choice([400, 500, 800, 1000])
    q = f"A random sample of {n} voters found that {p}% support a new park, with a margin of error of {e}%. Which is the most appropriate conclusion?"
    return mct(2, PSD, S_IF, q, f"It is plausible that between {p - e}% and {p + e}% of all voters support the park.",
               [(f"Exactly {p}% of all voters support the park.", "A sample gives an estimate, not an exact value."), (f"Between {p - e}% and {p + e}% of the sample support the park.", f"The sample value is exactly {p}%; the interval is about the population."), (f"The margin of error means {e}% of voters answered falsely.", "Margin of error is about random sampling variation, not lying.")],
               f"Estimate ± margin: {p} − {e} = {p - e} and {p} + {e} = {p + e}. This describes plausible values for the whole population.",
               "Larger random samples give smaller margins of error.", f"নমুনার ফল {p}% ± {e}%; সম্পূর্ণ জনগোষ্ঠীর জন্য {p - e}% থেকে {p + e}% সম্ভাব্য।",
               "A margin of error gives a range of plausible values for the POPULATION.", None, ["sample", "margin of error"])

# ======================= GEOMETRY AND TRIGONOMETRY =======================
def t_scale(r):
    k = r.choice([2, 3, 4, F(1, 2), F(3, 2)]); A = r.choice([12, 18, 24, 30, 40])
    q = f"A rectangle has an area of {A} square inches. Each side is multiplied by {fr(k)}. What is the area, in square inches, of the new rectangle?"
    v = A * k * k
    return mcq(2, GEO, S_AV, q, v, [(A * k, "Scaled the area by k instead of k²."), (A * k * 2, "Used 2k."), (A * k ** 3, "Used k³ (that is for volume).")],
               f"Area scales by k² = {fr(k * k)}: {A} × {fr(k * k)} = <b>{fr(v)}</b>.", "Brain teaser: double the sides → 4 times the area.",
               f"বাহু {fr(k)} গুণ হলে ক্ষেত্রফল {fr(k * k)} গুণ হয়: {fr(v)}।", "Scale factor k: lengths ×k, areas ×k², volumes ×k³.", None, ["area"])
def t_cyl(r):
    rr, h = r.randint(2, 6), r.randint(3, 10)
    q = f"A cylinder has radius {rr} centimeters and height {h} centimeters. Its volume is kπ cubic centimeters. What is the value of k?"
    v = rr * rr * h
    return sp(1, GEO, S_AV, q, v, f"V = πr²h = π({rr})²({h}) = {v}π, so <b>k = {v}</b>.", "The reference sheet gives V = πr²h.",
              f"V = πr²h = {v}π; তাই k = {v}।", "Cylinder volume = base area (πr²) × height.", "Using the diameter instead of the radius.", ["volume", "radius"])
def t_angles(r):
    a, b = r.randint(30, 80), r.randint(30, 80)
    q = f"In triangle ABC, the measure of angle A is {a}° and the measure of angle B is {b}°. What is the measure, in degrees, of the exterior angle at C?"
    return mcq(1, GEO, S_LA, q, a + b, [(180 - a - b, "That is the interior angle at C."), (360 - a - b, "Subtracted from 360."), (abs(a - b), "Subtracted the angles.")],
               f"Exterior angle = sum of the two remote interior angles = {a} + {b} = <b>{a + b}</b>°.", "Check: interior C = {0}°, and exterior + interior = 180°.".format(180 - a - b),
               f"বহিঃস্থ কোণ = বিপরীত দুই অন্তঃস্থ কোণের যোগফল = {a + b}°।", "Triangle angles add to 180°; an exterior angle equals the sum of the two opposite interior angles.", None, ["interior angle"], unit="°")
def t_pyth(r):
    a, b, c = r.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (20, 21, 29)])
    q = f"A ladder {c} feet long leans against a wall. The bottom of the ladder is {a} feet from the wall. How high up the wall, in feet, does the ladder reach?"
    return sp(1, GEO, S_RT2, q, b, f"a² + b² = c²: {a}² + h² = {c}² → h² = {c * c - a * a} → <b>h = {b}</b>.", "The ladder is the hypotenuse.",
              f"পিথাগোরাস: {a}² + h² = {c}², তাই h = {b} ফুট।", "Pythagorean theorem a² + b² = c² (c is the hypotenuse, opposite the right angle). Know triples: 3-4-5, 5-12-13, 8-15-17, 7-24-25.", "Adding instead of subtracting when finding a leg.", ["hypotenuse", "right triangle"])
def t_trig(r):
    a, b, c = r.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)])
    fn = r.choice(["sin", "cos", "tan"])
    q = f"In right triangle PQR, angle Q is the right angle, PQ = {a} and QR = {b}, so PR = {c}. What is the value of {fn} R?"
    v = {"sin": F(a, c), "cos": F(b, c), "tan": F(a, b)}[fn]
    return mcq(2, GEO, S_RT2, q, v, [(F(b, c) if fn != "cos" else F(a, c), "Used the wrong side for angle R (opposite vs adjacent)."), (F(b, a) if fn == "tan" else F(c, a), "Flipped the ratio."), (F(c, b), "Hypotenuse on top; sine and cosine are never greater than 1.")],
               f"For angle R: opposite side = PQ = {a}, adjacent = QR = {b}, hypotenuse = {c}. {fn} R = <b>{fr(v)}</b>.", "SOH-CAH-TOA: sin = opp/hyp, cos = adj/hyp, tan = opp/adj.",
               f"কোণ R এর বিপরীত বাহু {a}, সন্নিহিত {b}, অতিভুজ {c}; {fn} R = {fr(v)}।", "Label sides from the angle you are asked about.", None, ["sine", "cosine", "tangent", "hypotenuse"])
def t_cofunc(r):
    x = r.randint(10, 80); p, q2 = r.choice([(3, 5), (5, 13), (8, 17), (7, 25), (12, 13)])
    q = f"In a right triangle, sin x° = {p}/{q2}. What is the value of cos({90 - x} + x − x)°?".replace(f"({90 - x} + x − x)", "(90 − x)")
    return mcq(3, GEO, S_RT2, q, F(p, q2), [(F(q2 - p, q2), "Subtracted from 1."), (F(q2, p), "Took the reciprocal."), (F(_m.isqrt(q2 * q2 - p * p), q2), "That is cos x, not cos(90 − x).")],
               f"cos(90° − x) = sin x = <b>{p}/{q2}</b>.", "The two acute angles of a right triangle add to 90°, so the sine of one is the cosine of the other.",
               f"cos(90° − x) = sin x = {p}/{q2}।", "Cofunction identity: sin x = cos(90° − x).", None, ["sine", "cosine"])
def t_circle_eq(r):
    h, k, rr = r.randint(-6, 6), r.randint(-6, 6), r.randint(2, 9)
    D, E, Fc = -2 * h, -2 * k, h * h + k * k - rr * rr
    q = f"The equation of a circle in the xy-plane is x<sup>2</sup> + y<sup>2</sup> {'+' if D >= 0 else '−'} {abs(D)}x {'+' if E >= 0 else '−'} {abs(E)}y {'+' if Fc >= 0 else '−'} {abs(Fc)} = 0. What is the radius of the circle?"
    return sp(3, GEO, S_CI, q, rr, f"Complete the square: (x {'−' if h >= 0 else '+'} {abs(h)})² + (y {'−' if k >= 0 else '+'} {abs(k)})² = {h * h} + {k * k} {'−' if Fc >= 0 else '+'} {abs(Fc)} = {rr * rr}. Radius = √{rr * rr} = <b>{rr}</b>.",
              "Half of each linear coefficient, squared, completes the square.", f"বর্গ পূর্ণ করে (x − {h})² + (y − {k})² = {rr * rr}; ব্যাসার্ধ {rr}।",
              "Circle: (x − h)² + (y − k)² = r², center (h, k), radius r.", "Giving r² instead of r.", ["radius", "coordinate plane"])
def t_arc(r):
    rr, ang = r.randint(3, 12), r.choice([30, 45, 60, 90, 120, 135, 150])
    q = f"A circle has radius {rr}. A central angle of {ang}° cuts off an arc. The length of the arc is kπ. What is the value of k?"
    v = F(ang, 360) * 2 * rr
    return sp(2, GEO, S_CI, q, v, f"Arc = (angle/360) × 2πr = ({ang}/360) × 2π({rr}) = {fr(v)}π. <b>k = {fr(v)}</b>.", "An arc is a fraction of the circumference.",
              f"চাপের দৈর্ঘ্য = ({ang}/360) × 2π({rr}) = {fr(v)}π।", "Arc length = (θ/360°)·2πr. Sector area = (θ/360°)·πr².", "Using the area formula πr² for arc length.", ["arc", "central angle", "circumference"])
def t_similar(r):
    a, b, k = r.randint(3, 9), r.randint(4, 12), r.choice([2, 3, F(3, 2), F(5, 2)])
    q = f"Triangle ABC is similar to triangle DEF, with A corresponding to D and B to E. AB = {a}, BC = {b}, and DE = {fr(a * k)}. What is EF?"
    v = b * k
    return sp(2, GEO, S_LA, q, v, f"Scale factor = DE/AB = {fr(a * k)}/{a} = {fr(k)}. EF = {b} × {fr(k)} = <b>{fr(v)}</b>.", "Corresponding sides of similar triangles are proportional.",
              f"অনুপাত = {fr(k)}; EF = {b} × {fr(k)} = {fr(v)}।", "Similar triangles: same angles, sides in the same ratio.", "Matching non-corresponding sides.", ["similar triangles", "ratio"])

TEMPLATES = [t_lin1, t_lin2, t_nosol, t_cost, t_slope_meaning, t_twopoints, t_perp, t_sys, t_tickets, t_inf, t_ineq, t_budget,
             t_expand, t_dos, t_quad, t_disc, t_expo, t_halflife, t_vertex, t_comp, t_radical, t_exprule, t_nlsys,
             t_speed, t_upd, t_pct_of, t_pct_rev, t_mean_missing, t_median_change, t_prob_table, t_bestfit, t_moe,
             t_scale, t_cyl, t_angles, t_pyth, t_trig, t_cofunc, t_circle_eq, t_arc, t_similar]

def gen(n=18, seed=2026):
    r = random.Random(seed); out, seen = [], set()
    for t in TEMPLATES:
        made = tries = 0
        while made < n and tries < n * 30:
            tries += 1
            it = t(r)
            if it["q"] in seen: continue
            seen.add(it["q"]); it["gen"] = t.__name__; out.append(it); made += 1
    # second pass: extra items for Algebra and Advanced Math templates (largest share of each form)
    doms = {}
    for it in out: doms.setdefault(it["gen"], it["domain"])
    for t in TEMPLATES:
        if doms.get(t.__name__) not in ("Algebra", "Advanced Math"): continue
        made = tries = 0
        while made < 5 and tries < 150:
            tries += 1
            it = t(r)
            if it["q"] in seen: continue
            seen.add(it["q"]); it["gen"] = t.__name__; out.append(it); made += 1
    # real SAT math is ~75% multiple choice: turn some student-response items into 4-option questions
    k = 0
    for i, it in enumerate(out):
        if it["kind"] != "spr": continue
        k += 1
        if k % 5 in (1, 3): out[i] = to_mc(it, r)
    return out

def to_mc(it, r):
    v = F(it["accept"][0])
    cands = [(-v, "Sign error: the value has the wrong sign."), (2 * v, "Doubled: a factor of 2 was applied twice or not removed."),
             (v / 2, "Halved: a factor of 2 was left out."), (v + 1, "Off by one: check the last arithmetic step."),
             (v - 1, "Off by one: check the last arithmetic step."), (v + 2, "A computation slip; check each step.")]
    r.shuffle(cands)
    seen, opts = {fr(v)}, [(v, "Correct: this matches the work above.")]
    for c, why in cands:
        if c == v or fr(c) in seen or (v > 0 and c <= 0 and r.random() < 0.7): continue
        seen.add(fr(c)); opts.append((c, why))
        if len(opts) == 4: break
    opts.sort(key=lambda t: t[0])
    d = {k2: x for k2, x in it.items() if k2 not in ("accept", "kind")}
    d.update(kind="mc", opts=[fr(o) for o, _ in opts], why=[w for _, w in opts], ans=[[o for o, _ in opts].index(v)])
    return d

if __name__ == "__main__":
    items = gen()
    from collections import Counter
    print(len(items), Counter(i["domain"] for i in items), Counter(i["diff"] for i in items), Counter(i["kind"] for i in items))
