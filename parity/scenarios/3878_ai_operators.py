"""Arnold operators: aiSetParameter (selection, assignment) and aiMerge chained into defaultArnoldRenderOptions.operator, aiCollection / aiSwitchOperator inputs."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

import mtoa.core

mtoa.core.createOptions()
sp = cmds.createNode("aiSetParameter")
cmds.setAttr(sp + ".selection", "*pCube*", type="string")
cmds.setAttr(sp + ".assignment[0]", "visibility=0", type="string")
mg = cmds.createNode("aiMerge")
cmds.connectAttr(sp + ".out", mg + ".inputs[0]")
cmds.connectAttr(mg + ".out", "defaultArnoldRenderOptions.operator")
col = cmds.createNode("aiCollection")
cmds.setAttr(col + ".collection", "heroes", type="string")
cmds.setAttr(col + ".selection", "*hero*", type="string")
out_values = [cmds.getAttr(sp + ".selection"), cmds.getAttr(sp + ".assignment[0]"),
              cmds.getAttr(sp + ".assignment", mi=True), cmds.getAttr(col + ".collection")]
out_conns = {n: cmds.listConnections(n, c=True, p=True) for n in (sp, mg, col)}
out_opts = cmds.listConnections("defaultArnoldRenderOptions.operator", p=True)
