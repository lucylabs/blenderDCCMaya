"""Hypershade > Create > Math Utilities > Comparison: equal, greaterThan, lessThan, max, min (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Comparison/Equal', 'Hypershade/Create/Math Utilities/Comparison/Greater Than', 'Hypershade/Create/Math Utilities/Comparison/Less Than', 'Hypershade/Create/Math Utilities/Comparison/Max', 'Hypershade/Create/Math Utilities/Comparison/Min']}

import maya.cmds as cmds

out_nodes = {}
for t in ['equal', 'greaterThan', 'lessThan', 'max', 'min']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
