"""UV Editor > UV Sets > map1 (polyUVSet -currentUVSet map1) after making uvSet1 current."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/UV Sets/map1'], 'dump': ['uv_sets']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyUVSet(c, create=True, uvSet="uvSet1")
cmds.polyUVSet(c, currentUVSet=True, uvSet="uvSet1")
cmds.polyUVSet(c, currentUVSet=True, uvSet="map1")
out_cur = cmds.polyUVSet(c, q=True, currentUVSet=True)
