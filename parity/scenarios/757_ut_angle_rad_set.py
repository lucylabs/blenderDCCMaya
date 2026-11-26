"""currentUnit -angle rad, rotate 0.5 0 0 and setAttr rotateY 1.0 (radians), back to deg: 28.648 / 57.296."""
PARITY = {"issues": [229], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.currentUnit(angle="rad")
cmds.rotate(0.5, 0, 0, c)
cmds.setAttr(c + ".rotateY", 1.0)
out_rad = cmds.getAttr(c + ".rotate")[0]
cmds.currentUnit(angle="deg")
out_deg = cmds.getAttr(c + ".rotate")[0]
