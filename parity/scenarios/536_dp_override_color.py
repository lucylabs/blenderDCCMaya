"""Drawing Overrides colour: overrideColor index 13 (red), then RGB mode with overrideColorRGB (0.2, 0.6, 1)."""
PARITY = {"tol": {"out": 1e-5}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
cmds.setAttr(a + ".overrideEnabled", 1)
cmds.setAttr(a + ".overrideColor", 13)
out_index = [cmds.getAttr(a + ".overrideColor"), cmds.getAttr(a + ".overrideRGBColors")]
cmds.setAttr(a + ".overrideRGBColors", 1)
cmds.setAttr(a + ".overrideColorRGB", 0.2, 0.6, 1.0)
out_rgb = [cmds.getAttr(a + ".overrideRGBColors"), cmds.getAttr(a + ".overrideColorRGB")]
