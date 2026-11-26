"""Layer Editor > layer Reference (L1.displayType 2) and then visibility off."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Layer/Reference'], 'dump': ['layers']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
k = cmds.polyCone(n="cone")[0]
cmds.createDisplayLayer(a, c, name="L1", noRecurse=True)
cmds.setAttr("L1.displayType", 2)
cmds.setAttr("L1.visibility", 0)
out_dt = cmds.getAttr(a + ".overrideDisplayType")
out_ov = cmds.getAttr(a + ".overrideVisibility")
