"""polyUVSet -currentUVSet -uvSet map2 then query current and perInstance-less list."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["uv_sets"]}

import maya.cmds as cmds

m = cmds.polyCube(n="box")[0]
cmds.polyUVSet(m, create=True, uvSet='map2')
cmds.polyUVSet(m, currentUVSet=True, uvSet='map2')
out_cur = cmds.polyUVSet(m, q=True, currentUVSet=True)
out_count = cmds.polyEvaluate(m, uv=True)
