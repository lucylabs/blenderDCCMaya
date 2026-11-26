"""Animation layers: animLayer creates BaseAnimation as the root; two layers; -q -root / -children / parent."""
PARITY = {"issues": [111, 143], "tol": {}}

import maya.cmds as cmds

l1 = cmds.animLayer("layerA")
l2 = cmds.animLayer("layerB")
out_names = [l1, l2]
out_root = cmds.animLayer(q=True, root=True)
out_children = cmds.animLayer(out_root, q=True, children=True)
out_parent = cmds.animLayer(l2, q=True, parent=True)
out_weights = [cmds.animLayer(l, q=True, weight=True) for l in (l1, l2)]
out_type = cmds.nodeType(l1)
