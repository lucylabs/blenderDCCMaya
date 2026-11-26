"""Edit Mesh > Extrude, Local Scale 0.5 and Translate Z 0.5 (polyExtrudeFacet) on two top faces kept together."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Extrude']}

import maya.cmds as cmds

c = cmds.polyCube(n="box", sx=2)[0]
cmds.polyExtrudeFacet(c + ".f[2:3]", localScale=(0.5, 0.5, 1), localTranslateZ=0.5)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
