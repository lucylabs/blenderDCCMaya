"""Select > Components > Vertex Face (SelectVertexFaceMask): the component selection mask."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Components/Vertex Face']}

import maya.cmds as cmds
import maya.mel as mel

cmds.polyCube(n="box")
cmds.sphere(n="ns")
cmds.select("ns")
mel.eval("SelectVertexFaceMask")
out_m = [cmds.selectType(q=True, **{k: True}) for k in ('polymeshVtxFace', 'polymeshVertex')]
out_mode = cmds.selectMode(q=True, component=True)
