"""Cache > Alembic Cache > Export Selection to Alembic (AbcExport -sl) of the sphere, then imported into a new scene."""
PARITY = {'tol': {}, 'skip': ['uvs', 'edge_ids'], 'menu': ['Cache/Alembic Cache/Export Selection to Alembic...']}

import maya.cmds as cmds

import os
ABC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b13_export_sel.abc")
for plug in ("AbcExport", "AbcImport"):
    cmds.loadPlugin(plug, quiet=True)
c = cmds.polyCube(n="box")[0]
s = cmds.polySphere(n="ball")[0]
cmds.move(3, 0, 0, s)
cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
cmds.setKeyframe(c, attribute="translateY", t=10, v=5)
cmds.select(s)
cmds.AbcExport(j="-frameRange 1 10 -sl -file " + ABC)
cmds.file(new=True, force=True)
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(r for r in cmds.ls(assemblies=True) if r not in ("persp", "top", "front", "side"))
