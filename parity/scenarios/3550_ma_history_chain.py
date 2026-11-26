"""Maya ASCII: polyCube -> polyExtrudeFacet -> vertex tweak -> polySmooth, a per-face blinn (history replayed from the .ma)"""
PARITY = {'dump': ['materials'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

c = cmds.polyCube(n="ext")[0]
cmds.polyExtrudeFacet(c + ".f[1]", ltz=1)
cmds.move(0, 0.2, 0, c + ".vtx[0]", r=True)
cmds.polySmooth(c, dv=1)
m = cmds.shadingNode("blinn", asShader=True, n="bl")
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="blSG")
cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
cmds.sets(c + ".f[0:3]", e=True, forceElement=sg)
cmds.select(clear=True)
