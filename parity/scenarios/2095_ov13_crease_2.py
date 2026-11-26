"""Mesh > Smooth Proxy > Crease Tool (polyCrease -value 2) on the cube's top edges."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Smooth Proxy/Crease Tool'], 'dump': ['creases']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyCrease(b + ".e[1]", b + ".e[4:5]", value=2)
out_c = cmds.polyCrease(b + ".e[0:11]", q=True, value=True)
