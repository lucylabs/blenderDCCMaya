"""Layer Editor > layer Color (setAttr L1.color 13): the members' drawing override colour index."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Layer/Color'], 'dump': ['layers']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
k = cmds.polyCone(n="cone")[0]
cmds.createDisplayLayer(a, name="L1", noRecurse=True)
cmds.setAttr("L1.color", 13)
out_c = cmds.getAttr("L1.color")
out_oc = cmds.getAttr(a + ".overrideColor")
