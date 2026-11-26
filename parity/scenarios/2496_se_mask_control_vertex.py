"""Select > Components > Control Vertex (SelectCVsMask): the component selection mask."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Components/Control Vertex']}

import maya.cmds as cmds
import maya.mel as mel

cmds.polyCube(n="box")
cmds.sphere(n="ns")
cmds.select("ns")
mel.eval("SelectCVsMask")
out_m = [cmds.selectType(q=True, **{k: True}) for k in ('controlVertex', 'polymeshVertex')]
out_mode = cmds.selectMode(q=True, component=True)
