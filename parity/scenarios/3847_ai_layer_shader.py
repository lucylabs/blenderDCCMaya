"""aiLayerShader: two layers (input1 / input2 from aiStandardSurface, mix1 / mix2, enable flags), layer names."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

a = cmds.shadingNode("aiStandardSurface", asShader=True, n="base_mtl")
b = cmds.shadingNode("aiStandardSurface", asShader=True, n="dirt_mtl")
lay = cmds.shadingNode("aiLayerShader", asShader=True)
cmds.connectAttr(a + ".outColor", lay + ".input1")
cmds.connectAttr(b + ".outColor", lay + ".input2")
cmds.setAttr(lay + ".mix2", 0.4)
cmds.setAttr(lay + ".enable3", False)
cmds.setAttr(lay + ".name1", "base", type="string")
cmds.setAttr(lay + ".name2", "dirt", type="string")
out_values = {x: cmds.getAttr(lay + "." + x) for x in ("mix1", "mix2", "enable1", "enable2", "enable3", "name1",
                                                         "name2", "input1", "input2", "input3")}
out_conns = sorted(cmds.listConnections(lay, c=True, p=True))
