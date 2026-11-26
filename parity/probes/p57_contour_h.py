"""polyContourProjection on a 4x4 plane, centre vertex raised by h: all vertex UVs (p48 printed only symmetric ones);
plus a 6x6 plane with the centre raised, and a 4x4 plane with vertex 12 moved sideways in x (no height)."""
from mhelp import *
def run(h, sx=4, sy=4, vtx=12, dx=0.0):
    new(); p = cmds.polyPlane(n='sheet', sx=sx, sy=sy, w=1, h=1)[0]
    cmds.move(dx, h, 0, p + '.vtx[%d]' % vtx, r=True)
    cmds.polyContourProjection(p + '.f[*]')
    out = []
    for v in range((sx + 1) * (sy + 1)):
        uv = cmds.polyListComponentConversion(p + '.vtx[%d]' % v, tuv=True)
        out.append([round(x, 6) for x in cmds.polyEditUV(uv[0], q=True)])
    return out
for h in (0.01, 0.1, 0.25, 0.5, 1.0, 3.0):
    show('h%g' % h, run(h))
show('s6_h0.5', run(0.5, 6, 6, 24))
show('dx0.1', run(0.0, dx=0.1))
show('v6_h0.5', run(0.5, vtx=6))
