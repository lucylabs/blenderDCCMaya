"""Hypershade: ramp texture defaults (type, interpolation) and two colour entries set by script."""
PARITY = {"issues": [25, 122], "tol": {}}

import maya.cmds as cmds

r = cmds.shadingNode("ramp", asTexture=True)
out_defaults = [cmds.getAttr(r + ".type"), cmds.getAttr(r + ".interpolation"), cmds.getAttr(r + ".uWave"),
                cmds.getAttr(r + ".noise")]
cmds.setAttr(r + ".colorEntryList[0].position", 0.0)
cmds.setAttr(r + ".colorEntryList[0].color", 1, 0, 0, type="double3")
cmds.setAttr(r + ".colorEntryList[1].position", 1.0)
cmds.setAttr(r + ".colorEntryList[1].color", 0, 0, 1, type="double3")
cmds.setAttr(r + ".type", 1)
out_entries = cmds.getAttr(r + ".colorEntryList", multiIndices=True)
out_entry1 = cmds.getAttr(r + ".colorEntryList[1].color")
out_type = cmds.getAttr(r + ".type")
