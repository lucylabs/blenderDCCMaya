"""Edit Mesh > Transform (polyMoveFacet) on the top face: local translate Z 0.5 and scale 0.5."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit Mesh/Transform']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
out_node = cmds.polyMoveFacet(c + ".f[1]", localTranslateZ=0.5, scaleX=0.5, scaleY=0.5, scaleZ=0.5)
