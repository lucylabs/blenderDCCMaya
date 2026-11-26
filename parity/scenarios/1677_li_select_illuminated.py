"""Lighting/Shading > Select Objects Illuminated by Light (SelectObjectsIlluminatedByLight) with lamp1 selected, ballB unlinked."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Lighting/Shading/Select Objects Illuminated by Light']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]
cmds.move(3, 0, 0, b)
l1 = cmds.pointLight(n="lamp1")
l2 = cmds.spotLight(n="lamp2")
cmds.lightlink(b=True, light=l1, object=b)
cmds.select(l1)
mel.eval("SelectObjectsIlluminatedByLight")
out_sel = sorted(cmds.ls(sl=True))
