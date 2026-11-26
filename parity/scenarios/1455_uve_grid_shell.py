"""GridUV (default options) on a cube's faces; GUI Maya runs Modify > Match Grid (256 map, pixel centres)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Match Grid']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.polyAutoProjection(c + ".f[*]")
cmds.select(c + ".f[0:1]")
mel.eval("GridUV")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
