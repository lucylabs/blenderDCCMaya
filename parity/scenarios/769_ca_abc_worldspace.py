"""AbcExport -worldSpace -root |grp|box (group moved 5 and rotated 90): imported box is a root at its world position."""
PARITY = {"issues": [123], "tol": {"out": 1e-3}, "skip": ["uvs", "edge_ids"]}

import os

import maya.cmds as cmds

ABC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_ca_abc_worldspace.abc")
for plug in ("AbcExport", "AbcImport"):
    cmds.loadPlugin(plug, quiet=True)

c = cmds.polyCube(n="box")[0]
cmds.move(0, 2, 0, c)
g = cmds.group(c, n="grp")
cmds.move(5, 0, 0, g)
cmds.rotate(0, 90, 0, g)

cmds.AbcExport(j="-frameRange 1 1 -worldSpace -root |grp|box -file " + ABC)
cmds.delete(g)
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(r for r in cmds.ls(assemblies=True) if r not in ("persp", "top", "front", "side"))
out_ws = cmds.xform("box", q=True, ws=True, t=True)
out_ro = cmds.xform("box", q=True, ws=True, ro=True)
out_parent = cmds.listRelatives("box", parent=True)
