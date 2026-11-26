"""polyReduce -ver 1 -p 50 on a 20x20 sphere: do Maya's face counts depend on equal-cost tie-breaks? Tiny vertex
jitter (1e-6 .. 1e-4, seeded) or a rotation of the points changes nothing geometric but breaks the ties."""
from mhelp import *
import random
def run(jitter=0.0, rot=None, p=50, seed=1):
    new(); m = cmds.polySphere(sx=20, sy=20, n='ball')[0]
    if rot:
        cmds.rotate(rot[0], rot[1], rot[2], m + '.vtx[*]', r=True, os=True)
    if jitter:
        random.seed(seed)
        for i in range(cmds.polyEvaluate(m, v=True)):
            cmds.move(*(random.uniform(-jitter, jitter) for _ in range(3)), m + '.vtx[%d]' % i, r=True)
    cmds.polyReduce(m, ver=1, p=p)
    return cmds.polyEvaluate(m, v=True, f=True)
if __name__ == "__main__":
    show('base', run())
    for j in (1e-7, 1e-6, 1e-5, 1e-4):
        show('jit%g' % j, [run(j, seed=s) for s in (1, 2, 3)])
    show('rot', [run(rot=r) for r in ((0, 9, 0), (0, 4.5, 0), (90, 0, 0), (0, 0, 90))])
