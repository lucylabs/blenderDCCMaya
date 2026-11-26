"""AbcExport -uvWrite of a 2 x 2 plane, delete, AbcImport: mesh, UVs and polyEvaluate -uv come back."""
PARITY = {"issues": [123], "tol": {"out": 1e-4}, "skip": ["edge_ids"]}

import os

import maya.cmds as cmds

ABC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_ca_abc_uvwrite.abc")
for plug in ("AbcExport", "AbcImport"):
    cmds.loadPlugin(plug, quiet=True)

p = cmds.polyPlane(w=4, h=2, sx=2, sy=2, n="plate")[0]
cmds.move(1, 2, 0, p)
cmds.AbcExport(j="-frameRange 1 1 -uvWrite -root |plate -file " + ABC)
cmds.delete(p)
cmds.AbcImport(ABC, mode="import")
out_uvs = cmds.polyEvaluate("plate", uv=True)
out_counts = cmds.polyEvaluate("plate", v=True, f=True)
