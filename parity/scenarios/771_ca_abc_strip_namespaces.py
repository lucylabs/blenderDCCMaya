"""AbcExport -stripNamespaces of chr:box, delete, AbcImport: comes back as box."""
PARITY = {"issues": [123], "tol": {"out": 1e-3}, "skip": ["uvs", "edge_ids"]}

import os

import maya.cmds as cmds

ABC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_ca_abc_strip_namespaces.abc")
for plug in ("AbcExport", "AbcImport"):
    cmds.loadPlugin(plug, quiet=True)

cmds.namespace(add="chr")
c = cmds.polyCube(n="chr:box")[0]
cmds.move(1, 0, 0, c)
cmds.AbcExport(j="-frameRange 1 1 -stripNamespaces -root |chr:box -file " + ABC)
cmds.delete(c)
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(r for r in cmds.ls(assemblies=True) if r not in ("persp", "top", "front", "side"))
out_ws = cmds.xform("box", q=True, ws=True, t=True)
