"""Attribute Editor > Display > Drawing Overrides: overrideEnabled on, overrideDisplayType 2 (Reference), then
1 (Template); defaults first."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
out_defaults = [cmds.getAttr(a + ".overrideEnabled"), cmds.getAttr(a + ".overrideDisplayType"),
                cmds.getAttr(a + ".overrideShading"), cmds.getAttr(a + ".overrideVisibility")]
cmds.setAttr(a + ".overrideEnabled", 1)
cmds.setAttr(a + ".overrideDisplayType", 2)
out_ref = [cmds.getAttr(a + ".overrideEnabled"), cmds.getAttr(a + ".overrideDisplayType")]
cmds.setAttr(a + ".overrideDisplayType", 1)
out_tmpl = cmds.getAttr(a + ".overrideDisplayType")
