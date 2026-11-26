"""Select > Components > Hull (SelectHullsMask): the component selection mask."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Components/Hull']}

import maya.cmds as cmds
import maya.mel as mel

cmds.polyCube(n="box")
cmds.sphere(n="ns")
cmds.select("ns")
mel.eval("SelectHullsMask")
out_m = [cmds.selectType(q=True, **{k: True}) for k in ('hull', 'controlVertex')]
out_mode = cmds.selectMode(q=True, component=True)
