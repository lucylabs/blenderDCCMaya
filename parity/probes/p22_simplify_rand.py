"""Simplify on random small curves (seeded): kept key indices for several tol / tto, plus Maya's default flags."""
from mhelp import *
import random, json
c = None
def kept(times, vals, **kw):
    global c
    if c: cmds.delete(c)
    c = cmds.polyCube(n='b')[0]
    for t, v in zip(times, vals):
        cmds.setKeyframe(c, at='tx', t=t, v=v)
    cmds.filterCurve(c + '.tx', filter='simplify', **kw)
    kt = cmds.keyframe(c, at='tx', q=True, tc=True)
    return [min(range(len(times)), key=lambda i: abs(times[i] - k)) for k in kt]
new()
rng = random.Random(7)
cases = []
for n in range(300):
    m = rng.randint(3, 9)
    times = [1.0]
    for _ in range(m - 1):
        times.append(round(times[-1] + rng.choice([0.5, 1, 1, 1, 2, 3, rng.uniform(0.5, 4)]), 3))
    kind = rng.random()
    if kind < 0.3:
        vals = [round(rng.uniform(-2, 2), 3) for _ in times]
    elif kind < 0.6:
        s = rng.uniform(-1, 1); vals = [round(s * t + rng.gauss(0, 0.05), 4) for t in times]
    else:
        vals = [round(rng.choice([0, 0, 1, 0.5]) + rng.gauss(0, 0.02), 4) for t in times]
    tol = rng.choice([None, 0.01, 0.05, 0.1, 0.3])
    tto = rng.choice([None, 0.01, 0.03, 0.05, 0.1])
    kw = {}
    if tol is not None: kw['tol'] = tol
    if tto is not None: kw['tto'] = tto
    cases.append(dict(t=times, v=vals, tol=tol, tto=tto, kept=kept(times, vals, **kw)))
for cs in cases: print('case', json.dumps(cs))
