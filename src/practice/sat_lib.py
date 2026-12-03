"""Helpers for writing SAT practice questions compactly.

Every item has: kind, diff (1 easy, 2 medium, 3 hard), domain, skill, solve, expl, bn
and an optional learning layer: concept, why (one reason per option), traps, words, om (option meanings).
"""
L = "ABCD"

def rw(diff, domain, skill, passage, q, opts, ans, solve, expl, bn, why, concept=None, om=None):
    """Reading and Writing: one short passage, one question, four options."""
    assert len(opts) == 4 and len(why) == 4 and ans in L
    d = dict(kind="rw", diff=diff, domain=domain, skill=skill, passage=passage, q=q, opts=opts, ans=[L.index(ans)],
             solve=solve, expl=expl, bn=bn, why=why)
    if concept: d["concept"] = concept
    if om: d["om"] = True  # build fills option meanings from sat_words.W
    return d

def mc(diff, domain, skill, q, opts, ans, solve, expl, bn, why, concept=None, words=None):
    assert len(opts) == 4 and len(why) == 4 and ans in L
    d = dict(kind="mc", diff=diff, domain=domain, skill=skill, q=q, opts=opts, ans=[L.index(ans)], solve=solve, expl=expl, bn=bn, why=why)
    if concept: d["concept"] = concept
    if words: d["words"] = words
    return d

def spr(diff, domain, skill, q, answers, solve, expl, bn, concept=None, traps=None, words=None):
    """Student-produced response. answers: list of accepted values as strings (fractions allowed, e.g. '3/2')."""
    d = dict(kind="spr", diff=diff, domain=domain, skill=skill, q=q, accept=answers, solve=solve, expl=expl, bn=bn)
    if concept: d["concept"] = concept
    if traps: d["traps"] = traps
    if words: d["words"] = words
    return d
