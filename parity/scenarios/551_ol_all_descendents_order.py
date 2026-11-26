"""listRelatives -allDescendents order on a three-level hierarchy (Maya lists deepest / last first), with and
without -type transform."""
PARITY = {"tol": {}}

import maya.cmds as cmds

root = cmds.group(empty=True, n="root")
a = cmds.group(empty=True, n="a", parent=root)
b = cmds.group(empty=True, n="b", parent=root)
cmds.group(empty=True, n="a1", parent=a)
cmds.group(empty=True, n="a2", parent=a)
cmds.group(empty=True, n="b1", parent=b)
out_ad = cmds.listRelatives(root, allDescendents=True)
out_ad_t = cmds.listRelatives(root, allDescendents=True, type="transform")
out_children = cmds.listRelatives(root, children=True)
