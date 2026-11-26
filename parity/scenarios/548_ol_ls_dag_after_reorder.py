"""ls -dag / ls -assemblies order after reordering world-level objects (reorder -front at the world level)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

for n in ("a", "b", "c"):
    cmds.polyCube(n=n)
cmds.reorder("c", front=True)
out_assemblies = [n for n in cmds.ls(assemblies=True) if n not in ("persp", "top", "front", "side")]
out_dag = [n for n in cmds.ls(dag=True, type="transform") if n not in ("persp", "top", "front", "side")]
