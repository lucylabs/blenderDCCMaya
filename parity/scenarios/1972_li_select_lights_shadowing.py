"""Lighting/Shading > Select Lights Shadowing Object (SelectLightsShadowingObject) with lamp2's shadow link broken."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Lighting/Shading/Select Lights Shadowing Object']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
l1 = cmds.pointLight(n="lamp1")
l2 = cmds.spotLight(n="lamp2")
cmds.lightlink(b=True, light=l1, object=a)
cmds.lightlink(b=True, shadow=True, light=l2, object=a)
cmds.select(a)
mel.eval("SelectLightsShadowingObject")
out_sel = sorted(cmds.ls(sl=True))
