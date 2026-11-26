from mhelp import *
new(); c = cmds.cylinder(ax=(0,1,0), s=8, nsp=1, n='cy')[0]; show('cyl_in', srf(c))
for sv, ns in ((4, 8), (6, 8), (8, 8), (3, 8), (5, 8)):
    for i in range(ns + 1):
        new(); c = cmds.cylinder(ax=(0,1,0), s=ns, nsp=1, n='cy')[0]
        if i < ns:
            cmds.move(0, 0, 0.0, c + '.cv[0][%d]' % i, r=True)
            cmds.move(0, 1, 0, c + '.cv[*][%d]' % i, r=True)
        cmds.rebuildSurface(c, rpo=True, rt=0, kr=0, su=1, du=3, sv=sv, dv=3, dir=1)
        show('per_sv%d_%d' % (sv, i), srf(c))
