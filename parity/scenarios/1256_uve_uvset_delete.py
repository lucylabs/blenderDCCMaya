"""UV Editor > UV Sets > Delete Current UV Set on a sphere."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/UV Sets/Delete Current UV Set'], 'dump': ['uv_sets']}

import maya.cmds as cmds

c = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.polyUVSet(c, create=True, uvSet="uvSet1")
cmds.polyUVSet(c, currentUVSet=True, uvSet="uvSet1")
cmds.polyUVSet(c, delete=True)
out_all = cmds.polyUVSet(c, q=True, allUVSets=True)
out_cur = cmds.polyUVSet(c, q=True, currentUVSet=True)
