"""Hypershade > Create > Math Utilities > Transformation: crossProduct, distanceBetween, dotProduct, length, normalize, rotateVector, vectorProduct (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Cross Product', 'Hypershade/Create/Math Utilities/Transformation/Distance Between', 'Hypershade/Create/Math Utilities/Transformation/Dot Product', 'Hypershade/Create/Math Utilities/Transformation/Length', 'Hypershade/Create/Math Utilities/Transformation/Normalize', 'Hypershade/Create/Math Utilities/Transformation/Rotate Vector', 'Hypershade/Create/Math Utilities/Transformation/Vector Product']}

import maya.cmds as cmds

out_nodes = {}
for t in ['crossProduct', 'distanceBetween', 'dotProduct', 'length', 'normalize', 'rotateVector', 'vectorProduct']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
