"""Edit Mesh > Extrude (polyExtrudeFacet -keepFacesTogether 0 -ltz 0.5) on two faces."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Extrude']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyExtrudeFacet(b + ".f[0]", b + ".f[1]", keepFacesTogether=False, localTranslateZ=0.5)
