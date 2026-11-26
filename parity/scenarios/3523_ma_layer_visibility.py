"""Maya ASCII: Display layer V off: setAttr layer.visibility 0; the members' own visibility stays on (scene of 352_layer_visibility)"""
PARITY = {'dump': ['layers'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

a = cmds.polyCube()[0]
cmds.select(a)
lay = cmds.createDisplayLayer(name="hiddenLayer")
cmds.setAttr(lay + ".visibility", 0)
out_vis = cmds.getAttr(lay + ".visibility")
out_obj_vis = cmds.getAttr(a + ".visibility")
