"""Create > Empty Group (group -em) twice, one named: names, pivots, no children."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

g1 = cmds.group(em=True)
g2 = cmds.group(em=True, n="ctrl_grp")
out_names = [g1, g2]
out_children = cmds.listRelatives(g1, children=True)
