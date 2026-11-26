"""Hypershade > Create > General Utilities: uvChooser (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/General Utilities/Uv Chooser']}

import maya.cmds as cmds

out_nodes = {}
for t in ['uvChooser']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
