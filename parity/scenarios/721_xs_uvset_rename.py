"""polyUVSet -rename -uvSet map1 -newUVSet baseUV."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["uv_sets"]}

import maya.cmds as cmds

m = cmds.polyCube(n="box")[0]
cmds.polyUVSet(m, rename=True, uvSet='map1', newUVSet='baseUV')
out_all = cmds.polyUVSet(m, q=True, allUVSets=True)
out_cur = cmds.polyUVSet(m, q=True, currentUVSet=True)
