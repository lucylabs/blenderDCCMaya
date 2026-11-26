"""Display > Object Display > Geometry (toggle -state on -geometry) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Object Display/Geometry']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
mel.eval("HideObjectGeometry")
mel.eval("ShowObjectGeometry")
out_v = cmds.toggle(b, q=True, geometry=True)
