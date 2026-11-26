from mhelp import *
N = 13
for s in (1, 3, 5):
    for j in range(N):
        pts = [(i, 0, 0) for i in range(N)]
        pts[j] = (j, 1, 0)
        new(); c = cmds.curve(d=3, p=pts, n='z'); cmds.smoothCurve(c + '.cv[*]', rpo=True, s=s)
        show('imp_s%d_%d' % (s, j), crv(c))
    new(); c = cmds.curve(d=3, p=[(i, 0, 0) for i in range(N)], n='z'); cmds.smoothCurve(c + '.cv[*]', rpo=True, s=s)
    show('flat_s%d' % s, crv(c))
