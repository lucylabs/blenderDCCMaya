"""Select > Components > Edge (SelectEdgeMask) on a selected cube: hilite and component mask."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Components/Edge', 'UV Editor/Select/Components/Edge']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
mel.eval("SelectEdgeMask")
out_hl = cmds.ls(hilite=True)
out_pv = [cmds.selectType(q=True, polymeshEdge=True) for _ in (0,)]
out_mode = cmds.selectMode(q=True, component=True)
cmds.selectMode(object=True)
