from mhelp import *
for i in range(6):
    for j in range(6):
        new(); s = cmds.nurbsPlane(ax=(0, 1, 0), w=6, u=3, v=3, n='pl')[0]
        cmds.move(0, 1, 0, s + '.cv[%d][%d]' % (i, j), r=True)
        cmds.rebuildSurface(s, rpo=True, rt=0, kr=0, su=2, du=3, sv=2, dv=3, dir=2)
        show('k_%d_%d' % (i, j), srf(s))
