"""Display > Object Display > No Geometry (toggle -state off -geometry) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Object Display/No Geometry']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
mel.eval("HideObjectGeometry")
out_v = cmds.toggle(b, q=True, geometry=True)
