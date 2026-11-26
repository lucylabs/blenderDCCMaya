"""Display > Wireframe Color (color -rgbColor 1 0 0) on a cube: drawing override colour."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Wireframe Color...']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
cmds.color(a, rgbColor=(1, 0, 0))
out_rgb = cmds.getAttr(a + ".wireColorRGB")[0]
out_on = cmds.getAttr(a + ".useObjectColor")
