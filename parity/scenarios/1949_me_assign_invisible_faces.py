"""Edit Mesh > Assign Invisible Faces (PolyAssignSubdivHole: polyHole -assignHole 1) on one face of a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Assign Invisible Faces']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b + ".f[1]")
mel.eval("PolyAssignSubdivHole")
out_h = cmds.ls(type="polyHoleFace")
