"""Isolate-style: four cubes, hide everything except the selection (cmds.hide on ls -assemblies minus selection)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cubes = [cmds.polyCube(n="box%d" % i)[0] for i in range(4)]
cmds.select(cubes[1], cubes[3])
keep = set(cmds.ls(selection=True))
others = [n for n in cmds.ls(assemblies=True) if n not in keep and cmds.listRelatives(n, shapes=True, type="mesh")]
cmds.hide(others)
out_vis = [cmds.getAttr(c + ".visibility") for c in cubes]
out_others = sorted(others)
