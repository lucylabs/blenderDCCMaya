"""Edit Mesh > Circularize (polyCircularize -radialOffset 0.2) of a 3x3 plane's middle faces."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Circularize']}

import maya.cmds as cmds

p = cmds.polyPlane(w=3, h=3, sx=3, sy=3, n="pl")[0]
cmds.polyCircularize(p + ".f[4]", radialOffset=0.2)
