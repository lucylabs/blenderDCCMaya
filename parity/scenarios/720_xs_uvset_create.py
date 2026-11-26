"""UV Set Editor > New (polyUVSet -create -uvSet map2): sets listed, current stays map1."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["uv_sets"]}

import maya.cmds as cmds

m = cmds.polyCube(n="box")[0]
out_new = cmds.polyUVSet(m, create=True, uvSet='map2')
out_all = cmds.polyUVSet(m, q=True, allUVSets=True)
out_cur = cmds.polyUVSet(m, q=True, currentUVSet=True)
