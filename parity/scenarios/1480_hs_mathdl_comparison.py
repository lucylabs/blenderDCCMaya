"""Hypershade > Create > Math Linear Utilities > Comparison: equalDL, greaterThanDL, lessThanDL, maxDL, minDL (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Comparison/Equal Double Linear', 'Hypershade/Create/Math Linear Utilities/Comparison/Greater Than Double Linear', 'Hypershade/Create/Math Linear Utilities/Comparison/Less Than Double Linear', 'Hypershade/Create/Math Linear Utilities/Comparison/Max Double Linear', 'Hypershade/Create/Math Linear Utilities/Comparison/Min Double Linear']}

import maya.cmds as cmds

out_nodes = {}
for t in ['equalDL', 'greaterThanDL', 'lessThanDL', 'maxDL', 'minDL']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
