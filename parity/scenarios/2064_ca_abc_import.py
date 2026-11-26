"""Cache > Alembic Cache > Import Alembic (AbcImport -mode import) into a scene that has a cone."""
PARITY = {'tol': {}, 'skip': ['uvs', 'edge_ids'], 'menu': ['Cache/Alembic Cache/Import Alembic...']}

import maya.cmds as cmds

import os
ABC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b13_import.abc")
for plug in ("AbcExport", "AbcImport"):
    cmds.loadPlugin(plug, quiet=True)
c = cmds.polyCube(n="box")[0]
s = cmds.polySphere(n="ball")[0]
cmds.move(3, 0, 0, s)
cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
cmds.setKeyframe(c, attribute="translateY", t=10, v=5)
cmds.AbcExport(j="-frameRange 1 10 -root |box -file " + ABC)
cmds.delete(c)
cmds.polyCone(n="cone")
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(r for r in cmds.ls(assemblies=True) if r not in ("persp", "top", "front", "side"))
cmds.currentTime(5)
out_y = cmds.xform("box", q=True, ws=True, t=True)
