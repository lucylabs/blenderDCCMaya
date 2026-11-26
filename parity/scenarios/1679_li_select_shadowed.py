"""Lighting/Shading > Select Objects Shadowed by Light (SelectObjectsShadowedByLight) with lamp1 selected, ballB's shadow link broken."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Lighting/Shading/Select Objects Shadowed by Light']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]
cmds.move(3, 0, 0, b)
l1 = cmds.pointLight(n="lamp1")
l2 = cmds.spotLight(n="lamp2")
cmds.lightlink(b=True, light=l1, object=b)
cmds.lightlink(b=True, shadow=True, light=l1, object=b)
cmds.select(l1)
mel.eval("SelectObjectsShadowedByLight")
out_sel = sorted(cmds.ls(sl=True))
