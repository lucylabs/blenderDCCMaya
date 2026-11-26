"""UV Editor > Modify > Map Border (MapUVBorder, default options) on a cylinder's side shell."""
PARITY = {'tol': {'uv': 0.001}, 'skip': [], 'menu': ['UV Editor/Modify/Map Border']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=3, sy=3)[0]
cmds.select(c + ".f[*]")
mel.eval("MapUVBorder")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
