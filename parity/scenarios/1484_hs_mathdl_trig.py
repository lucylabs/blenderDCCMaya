"""Hypershade > Create > Math Linear Utilities > Trigonometry: acosDL, asinDL, atan2DL, atanDL, cosDL, sinDL, tanDL (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Trigonometry/Acos Double Linear', 'Hypershade/Create/Math Linear Utilities/Trigonometry/Asin Double Linear', 'Hypershade/Create/Math Linear Utilities/Trigonometry/Atan 2 Double Linear', 'Hypershade/Create/Math Linear Utilities/Trigonometry/Atan Double Linear', 'Hypershade/Create/Math Linear Utilities/Trigonometry/Cos Double Linear', 'Hypershade/Create/Math Linear Utilities/Trigonometry/Sin Double Linear', 'Hypershade/Create/Math Linear Utilities/Trigonometry/Tan Double Linear']}

import maya.cmds as cmds

out_nodes = {}
for t in ['acosDL', 'asinDL', 'atan2DL', 'atanDL', 'cosDL', 'sinDL', 'tanDL']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
