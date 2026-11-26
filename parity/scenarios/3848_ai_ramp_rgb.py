"""aiRampRgb ramp multi: default points (getAttr -multiIndices), set positions / colours / interpolation, add a third point, removeMultiInstance; aiRampFloat the same."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

r = cmds.shadingNode("aiRampRgb", asUtility=True)
out_default = [cmds.getAttr(r + ".ramp", mi=True), cmds.getAttr(r + ".type"), cmds.getAttr(r + ".input")]
out_points = [[cmds.getAttr("%s.ramp[%d].ramp_Position" % (r, i)), cmds.getAttr("%s.ramp[%d].ramp_Color" % (r, i)),
               cmds.getAttr("%s.ramp[%d].ramp_Interp" % (r, i))] for i in (cmds.getAttr(r + ".ramp", mi=True) or [])]
cmds.setAttr(r + ".ramp[0].ramp_Color", 1, 0, 0, type="double3")
cmds.setAttr(r + ".ramp[1].ramp_Position", 0.8)
cmds.setAttr(r + ".ramp[2].ramp_Position", 0.5)
cmds.setAttr(r + ".ramp[2].ramp_Color", 0, 1, 0, type="double3")
cmds.setAttr(r + ".ramp[2].ramp_Interp", 0)
cmds.setAttr(r + ".type", 3)
out_set = [cmds.getAttr(r + ".ramp", mi=True), cmds.getAttr(r + ".ramp[2].ramp_Color"),
           cmds.getAttr(r + ".ramp[1].ramp_Position"), cmds.getAttr(r + ".ramp[2].ramp_Interp"),
           cmds.getAttr(r + ".type")]
cmds.removeMultiInstance(r + ".ramp[1]", b=True)
out_removed = cmds.getAttr(r + ".ramp", mi=True)
f = cmds.shadingNode("aiRampFloat", asUtility=True)
out_float = [cmds.getAttr(f + ".ramp", mi=True)] + [
    [cmds.getAttr("%s.ramp[%d].ramp_Position" % (f, i)), cmds.getAttr("%s.ramp[%d].ramp_FloatValue" % (f, i))]
    for i in (cmds.getAttr(f + ".ramp", mi=True) or [])]
