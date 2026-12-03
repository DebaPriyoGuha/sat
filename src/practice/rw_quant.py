"""Command of Evidence (Quantitative) generator: small data tables on interesting topics with fresh numbers.
Each item asks which choice uses the data to support a claim; distractors are true-but-irrelevant or false."""
import random
II = "Information and Ideas"
TOPICS = [
("Hours of sunlight per day", "City", ["Dhaka", "Oslo", "Cairo"], ["June", "December"], "hours", "a researcher studying daylight"),
("Average weekly screen time (hours)", "Age group", ["10 to 14", "15 to 19", "20 to 24"], ["2019", "2024"], "hours", "a health researcher"),
("Number of sea turtle nests counted", "Beach", ["Beach A", "Beach B", "Beach C"], ["2015", "2025"], "nests", "a conservation team"),
("Average test score (out of 100)", "Study method", ["Rereading", "Self-testing", "Highlighting"], ["Week 1", "Week 4"], "points", "a psychology student"),
("Bicycles sold (thousands)", "Country", ["Netherlands", "Bangladesh", "Japan"], ["2020", "2025"], "thousand bicycles", "an economics student"),
("Monthly rainfall (mm)", "Region", ["Sylhet", "Rajshahi", "Khulna"], ["April", "July"], "mm", "a geography student"),
("Bird species recorded", "Park", ["North Park", "River Park", "City Square"], ["Spring", "Autumn"], "species", "a team of birdwatchers"),
("Electricity from solar power (%)", "Country", ["Country X", "Country Y", "Country Z"], ["2015", "2025"], "percentage points", "an energy analyst"),
("Books borrowed per member", "Library", ["Central", "East", "West"], ["2018", "2024"], "books", "a librarian"),
("Hours of sleep per night (average)", "Group", ["Students with phones in bedroom", "Students without phones in bedroom", "Teachers"], ["Weekdays", "Weekends"], "hours", "a sleep researcher"),
]
def gen(seed=77):
    r = random.Random(seed); out = []
    for k in range(3):
        for cap, rowh, rows, cols, unit, who in TOPICS:
            while True:
                a = [r.randint(5, 60) for _ in rows]; b = [x + r.randint(-15, 30) for x in a]
                ch = [y - x for x, y in zip(a, b)]
                if len(set(ch)) == 3 and max(ch) > 0 and min(b) > 0 and len(set(b)) == 3: break
            i = ch.index(max(ch)); j = b.index(max(b))
            kind = ["increase", "highest", "compare"][k]
            tab = f"<table class=\"data\"><caption>{cap}</caption><tr><th>{rowh}</th><th>{cols[0]}</th><th>{cols[1]}</th></tr>" + "".join(f"<tr><td>{n}</td><td>{x}</td><td>{y}</td></tr>" for n, x, y in zip(rows, a, b)) + "</table>"
            o = [n for n in range(3) if n != i]
            if kind == "increase":
                claim = f"{who.capitalize()} claims that, from {cols[0]} to {cols[1]}, the greatest increase was for {rows[i]}."
                right = f"{rows[i]} rose by {ch[i]} {unit}, more than {rows[o[0]]} ({ch[o[0]]:+d}) or {rows[o[1]]} ({ch[o[1]]:+d})."
                wr = [(f"{rows[j if j != i else o[0]]} had {b[j if j != i else o[0]]} in {cols[1]}.", "One value alone shows no change, so it cannot show the greatest increase."),
                      (f"{rows[o[0]]} had {a[o[0]]} in {cols[0]}.", "A single starting value does not compare increases."),
                      (f"In {cols[0]}, {rows[a.index(max(a))]} had the highest value.", "The claim is about change, not the starting level.")]
                bn = f"দাবি: সবচেয়ে বেশি বৃদ্ধি {rows[i]}-এ। প্রমাণ: তিনটির পরিবর্তন তুলনা করতে হবে ({ch[i]} সবচেয়ে বেশি)।"
                d = 2
            elif kind == "highest":
                claim = f"{who.capitalize()} claims that in {cols[1]}, {rows[j]} had the highest value of the three."
                right = f"In {cols[1]}, {rows[j]} had {b[j]}, compared with {', '.join(f'{b[n]} for {rows[n]}' for n in range(3) if n != j)}."
                oj = [n for n in range(3) if n != j]
                wr = [(f"In {cols[0]}, {rows[j]} had {a[j]}.", f"The claim is about {cols[1]}, not {cols[0]}."),
                      (f"{rows[oj[0]]} changed by {ch[oj[0]]:+d} {unit}.", "Change is not the same as the highest value."),
                      (f"{rows[oj[1]]} had {b[oj[1]]} in {cols[1]}.", "One other value alone does not show which is highest.")]
                bn = f"দাবি: {cols[1]}-এ {rows[j]} সবচেয়ে বেশি। প্রমাণ: {cols[1]} কলামের তিনটি মান তুলনা ({b[j]} সর্বোচ্চ)।"
                d = 1
            else:
                lo = ch.index(min(ch))
                claim = f"{who.capitalize()} notes that {rows[lo]} changed the least between {cols[0]} and {cols[1]}, while {rows[i]} changed the most."
                right = f"{rows[lo]} went from {a[lo]} to {b[lo]} ({ch[lo]:+d}), while {rows[i]} went from {a[i]} to {b[i]} ({ch[i]:+d})."
                m = [n for n in range(3) if n not in (lo, i)][0]
                wr = [(f"{rows[m]} went from {a[m]} to {b[m]}.", f"{rows[m]} is not part of the claim."),
                      (f"{rows[lo]} had {b[lo]} in {cols[1]}.", "One value does not show a change."),
                      (f"{rows[i]} had {a[i]} in {cols[0]}.", "One value does not show a change.")]
                bn = f"দাবি: {rows[lo]}-এর পরিবর্তন সবচেয়ে কম, {rows[i]}-এর সবচেয়ে বেশি। দুটির শুরু ও শেষের মান দিয়ে প্রমাণ।"
                d = 3
            opts = [right] + [w for w, _ in wr]
            why = ["Correct: it uses the right numbers to show exactly what the claim says."] + [x for _, x in wr]
            out.append(dict(kind="rw", diff=d, domain=II, skill="Command of Evidence (Quantitative)", passage=tab + claim,
                            q="Which choice most effectively uses data from the table to support the claim?", opts=opts, ans=[0], why=why,
                            solve=f"The claim is about {'change' if kind != 'highest' else 'the ' + cols[1] + ' values'}. Only one option gives the numbers that prove it: <b>{right}</b>",
                            expl="Find the key word in the claim (increase, highest, least), then check every number against the table.",
                            bn=bn, concept="Quantitative evidence: the data must match the claim's exact comparison (change vs. level, which year, which group).", gen="quant_" + kind))
    return out
