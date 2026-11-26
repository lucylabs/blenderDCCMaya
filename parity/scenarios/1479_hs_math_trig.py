"""Hypershade > Create > Math Utilities > Trigonometry: acos, asin, atan, atan2, cos, pi, sin, tan (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Trigonometry/Acos', 'Hypershade/Create/Math Utilities/Trigonometry/Asin', 'Hypershade/Create/Math Utilities/Trigonometry/Atan', 'Hypershade/Create/Math Utilities/Trigonometry/Atan 2', 'Hypershade/Create/Math Utilities/Trigonometry/Cos', 'Hypershade/Create/Math Utilities/Trigonometry/Pi', 'Hypershade/Create/Math Utilities/Trigonometry/Sin', 'Hypershade/Create/Math Utilities/Trigonometry/Tan']}

import maya.cmds as cmds

out_nodes = {}
for t in ['acos', 'asin', 'atan', 'atan2', 'cos', 'pi', 'sin', 'tan']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
