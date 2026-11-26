"""Select > Components > Edit Point (SelectPointsMask: setSelectMode points Components): the component mask."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Components/Edit Point']}

import maya.cmds as cmds
import maya.mel as mel

cmds.polyCube(n="box")
cmds.sphere(n="ns")
cmds.select("ns")
mel.eval("SelectPointsMask")
out_m = [cmds.selectType(q=True, **{k: True}) for k in ('editPoint', 'controlVertex', 'curveParameterPoint')]
out_mode = cmds.selectMode(q=True, component=True)
