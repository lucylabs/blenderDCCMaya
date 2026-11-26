"""Edit Mesh > Extrude (polyExtrudeFacet -twist 45 -taper 0.5 -divisions 2 -ltz 1) on the top face."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Extrude']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyExtrudeFacet(b + ".f[1]", divisions=2, localTranslateZ=1, twist=45, taper=0.5)
