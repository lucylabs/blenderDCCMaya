"""polyUVSet -create map2 then -delete map2: back to map1 only."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["uv_sets"]}

import maya.cmds as cmds

m = cmds.polyCube(n="box")[0]
cmds.polyUVSet(m, create=True, uvSet='map2')
cmds.polyUVSet(m, delete=True, uvSet='map2')
out_all = cmds.polyUVSet(m, q=True, allUVSets=True)
