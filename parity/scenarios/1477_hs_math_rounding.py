"""Hypershade > Create > Math Utilities > Rounding: ceil, clampRange, floor, round, smoothStep, truncate (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Rounding/Ceil', 'Hypershade/Create/Math Utilities/Rounding/Clamp Range', 'Hypershade/Create/Math Utilities/Rounding/Floor', 'Hypershade/Create/Math Utilities/Rounding/Round', 'Hypershade/Create/Math Utilities/Rounding/Smooth Step', 'Hypershade/Create/Math Utilities/Rounding/Truncate']}

import maya.cmds as cmds

out_nodes = {}
for t in ['ceil', 'clampRange', 'floor', 'round', 'smoothStep', 'truncate']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
