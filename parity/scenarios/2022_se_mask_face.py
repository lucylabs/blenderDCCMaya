"""Select > Components > Face (SelectFacetMask) on a selected cube: hilite and component mask."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Components/Face', 'UV Editor/Select/Components/Face']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
mel.eval("SelectFacetMask")
out_hl = cmds.ls(hilite=True)
out_pv = [cmds.selectType(q=True, polymeshFace=True) for _ in (0,)]
out_mode = cmds.selectMode(q=True, component=True)
cmds.selectMode(object=True)
