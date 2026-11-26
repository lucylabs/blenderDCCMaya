"""polyContourProjection on a 4x4 plane with the centre vertex raised by h: the UVs of row 2 (u) as h changes; and a
plane with a whole row raised (a ridge) and a 6x4 plane."""
from mhelp import *
def run(h, sx=4, sy=4, vtx=12, w=1.0):
    new(); p = cmds.polyPlane(n='sheet', sx=sx, sy=sy, w=w, h=1)[0]
    if isinstance(vtx, int):
        cmds.move(0, h, 0, p + '.vtx[%d]' % vtx, r=True)
    else:
        for v in vtx:
            cmds.move(0, h, 0, p + '.vtx[%d]' % v, r=True)
    cmds.polyContourProjection(p + '.f[*]')
    out = {}
    for v in range((sx + 1) * (sy + 1)):
        uv = cmds.polyListComponentConversion(p + '.vtx[%d]' % v, tuv=True)
        out[v] = [round(x, 6) for x in cmds.polyEditUV(uv[0], q=True)]
    return out
if __name__ == "__main__":
    for h in (0.0, 0.1, 0.25, 0.5, 1.0, 2.0):
        r = run(h)
        show('h%g' % h, [r[v][0] for v in range(10, 15)] + [r[v][1] for v in (2, 7, 12, 17, 22)] + [r[6], r[8], r[16]])
    r = run(0.5, vtx=11)
    show('v11', r)
    r = run(0.5, vtx=[10, 11, 12, 13, 14])
    show('ridge', r)
