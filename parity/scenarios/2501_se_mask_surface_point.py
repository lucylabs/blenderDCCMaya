"""Select > Components > Surface Point (SelectSurfacePointsMask): the component selection mask."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Components/Surface Point']}

import maya.cmds as cmds
import maya.mel as mel

cmds.polyCube(n="box")
cmds.sphere(n="ns")
cmds.select("ns")
mel.eval("SelectSurfacePointsMask")
out_m = [cmds.selectType(q=True, **{k: True}) for k in ('surfaceParameterPoint', 'controlVertex')]
out_mode = cmds.selectMode(q=True, component=True)
