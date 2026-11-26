"""Hypershade > Create > Math Linear Utilities > Transformation: crossProductDL, dotProductDL, lengthDL, normalizeDL, rotateVectorDL (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Transformation/Cross Product Double Linear', 'Hypershade/Create/Math Linear Utilities/Transformation/Dot Product Double Linear', 'Hypershade/Create/Math Linear Utilities/Transformation/Length Double Linear', 'Hypershade/Create/Math Linear Utilities/Transformation/Normalize Double Linear', 'Hypershade/Create/Math Linear Utilities/Transformation/Rotate Vector Double Linear']}

import maya.cmds as cmds

out_nodes = {}
for t in ['crossProductDL', 'dotProductDL', 'lengthDL', 'normalizeDL', 'rotateVectorDL']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
