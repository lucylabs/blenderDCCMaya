from mhelp import *
for su, nu_in in ((2, 3), (4, 3), (3, 3), (2, 5), (1, 3)):
    for i in range(nu_in + 3):
        new(); p = cmds.nurbsPlane(ax=(0, 1, 0), w=6, u=nu_in, v=3, n='pl')[0]
        cmds.move(0, 1, 0, p + '.cv[%d][2]' % i, r=True)
        cmds.rebuildSurface(p, rpo=True, rt=0, kr=0, su=su, du=3, sv=3, dv=3, dir=0)
        show('imp_su%d_in%d_%d' % (su, nu_in, i), srf(p))
