"""UV Layout: polyLayoutUV -l 2 -sc 1 -rbf 0 -ps 5 (into square, uniform scale, 5% spacing) on a cube."""
PARITY = {}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.polyLayoutUV(cube + ".f[*]", layout=2, scale=1, rotateForBestFit=0, percentageSpace=5)
