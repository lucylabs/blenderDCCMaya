"""UV Editor > Modify > Gather Shells (texGatherShells): one shell moved outside 0-1."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Gather Shells']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.polyAutoProjection(c + ".f[*]")
cmds.polyEditUV(c + ".map[0:3]", u=2.5, v=1.5)
cmds.select(c + ".f[*]")
mel.eval("texGatherShells")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
