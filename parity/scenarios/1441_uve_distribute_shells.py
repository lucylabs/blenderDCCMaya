"""UV Editor > Modify > Distribute Shells (DistributeShells, default options) on two combined planes whose UV shells overlap."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Distribute Shells']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyPlane(n="p1", sx=1, sy=1)[0]
b = cmds.polyPlane(n="p2", sx=1, sy=1)[0]
cmds.move(2, 0, 0, b)
c = cmds.polyUnite(a, b, n="box", ch=False)[0]
cmds.select(c + ".f[*]")
mel.eval("DistributeShells")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
