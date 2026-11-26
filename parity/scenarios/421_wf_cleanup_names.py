"""Workflow: tidy an imported-style scene. Nested groups with default names, search/replace pCube -> crate, ungroup the
inner group, center pivots, freeze, delete an empty group."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

cubes = []
for i in range(3):
    c = cmds.polyCube()[0]
    cmds.move(i * 2, i, 0, c)
    cubes.append(c)
inner = cmds.group(cubes[:2])
outer = cmds.group(inner, cubes[2])
empty = cmds.group(empty=True, n="old_grp")
cmds.select(outer, hierarchy=True)
mel.eval('searchReplaceNames "pCube" "crate" "selected"')
cmds.ungroup(inner)
kids = cmds.listRelatives(outer, children=True)
cmds.xform(kids, centerPivots=True)
cmds.makeIdentity(kids, apply=True, t=1, r=1, s=1)
cmds.delete(empty)
out_kids = sorted(cmds.listRelatives(outer, children=True))
out_rp = [cmds.xform(k, q=True, ws=True, rp=True) for k in sorted(kids)]
