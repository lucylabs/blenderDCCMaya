"""Select > Components > Isoparm (SelectLinesMask: setSelectMode lines Components): the component mask."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Components/Isoparm']}

import maya.cmds as cmds
import maya.mel as mel

cmds.polyCube(n="box")
cmds.sphere(n="ns")
cmds.select("ns")
mel.eval("SelectLinesMask")
out_m = [cmds.selectType(q=True, **{k: True}) for k in ('isoparm', 'hull', 'controlVertex')]
out_mode = cmds.selectMode(q=True, component=True)
