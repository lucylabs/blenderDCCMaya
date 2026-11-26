"""Lighting/Shading > Select Lights Illuminating Object (SelectLightsIlluminatingObject) with lamp1 unlinked from the cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Lighting/Shading/Select Lights Illuminating Object']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
l1 = cmds.pointLight(n="lamp1")
l2 = cmds.spotLight(n="lamp2")
cmds.lightlink(b=True, light=l1, object=a)
cmds.select(a)
mel.eval("SelectLightsIlluminatingObject")
out_sel = sorted(cmds.ls(sl=True))
