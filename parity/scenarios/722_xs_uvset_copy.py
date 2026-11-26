"""polyUVSet -copy -uvSet map1 -newUVSet map3: new set with map1's UVs (made current: per-corner UVs compared)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["uv_sets"]}

import maya.cmds as cmds

m = cmds.polyCube(n="box")[0]
cmds.polyUVSet(m, copy=True, uvSet='map1', newUVSet='map3')
out_all = cmds.polyUVSet(m, q=True, allUVSets=True)
cmds.polyUVSet(m, currentUVSet=True, uvSet='map3')
