"""Select > Components > Curve Point (SelectCurvePointsMask): the component selection mask."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Components/Curve Point']}

import maya.cmds as cmds
import maya.mel as mel

cmds.polyCube(n="box")
cmds.sphere(n="ns")
cmds.select("ns")
mel.eval("SelectCurvePointsMask")
out_m = [cmds.selectType(q=True, **{k: True}) for k in ('curveParameterPoint', 'surfaceParameterPoint')]
out_mode = cmds.selectMode(q=True, component=True)
