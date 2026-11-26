"""Flip V about the 0.5 line: polyFlipUV -ft 1 -local 0 on every face of a cube."""
PARITY = {}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.polyFlipUV(cube + ".f[*]", flipType=1, local=False)
