"""UV Editor > UV Sets > Copy UVs to UV Set > Copy into New UV Set on a sphere."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/UV Sets/Copy UVs to UV Set/Copy into New UV Set'], 'dump': ['uv_sets']}

import maya.cmds as cmds

c = cmds.polySphere(n="ball", sx=8, sy=6)[0]
out_r = cmds.polyUVSet(c, copy=True, uvSet="map1", newUVSet="uvSet1")
out_all = cmds.polyUVSet(c, q=True, allUVSets=True)
out_cur = cmds.polyUVSet(c, q=True, currentUVSet=True)
