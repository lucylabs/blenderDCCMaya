"""UV Toolkit Flip U: polyFlipUV -ft 0 -local on the cube's top face shell."""
PARITY = {}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.polyFlipUV(cube + ".f[1]", flipType=0, local=True)
