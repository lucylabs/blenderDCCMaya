"""polyReduce -ver 1 -p 30 -kqw 1 on the 746 plane (12x12, vtx 84 raised 1): vertex / face counts vs kqw and vs a rigid
rotation of the points (tie-break sensitivity of the vertex count too?)."""
from mhelp import *
def run(kqw, rot=None, p=30):
    new(); m = cmds.polyPlane(w=4, h=4, sx=12, sy=12, n='pl')[0]
    cmds.move(0, 1, 0, m + '.vtx[84]', r=True)
    if rot:
        cmds.rotate(rot[0], rot[1], rot[2], m + '.vtx[*]', r=True, os=True)
    cmds.polyReduce(m, ver=1, p=p, kqw=kqw)
    return cmds.polyEvaluate(m, v=True, f=True)
if __name__ == "__main__":
    for k in (0, 0.5, 1):
        show('kqw%g' % k, [run(k)] + [run(k, rot=r) for r in ((0, 90, 0), (0, 37, 0), (90, 0, 0), (0, 0, 90))])
