"""Hypershade > Create > Math Linear Utilities > Rounding: ceilDL, clampRangeDL, floorDL, roundDL, smoothStepDL, truncateDL (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Rounding/Ceil Double Linear', 'Hypershade/Create/Math Linear Utilities/Rounding/Clamp Range Double Linear', 'Hypershade/Create/Math Linear Utilities/Rounding/Floor Double Linear', 'Hypershade/Create/Math Linear Utilities/Rounding/Round Double Linear', 'Hypershade/Create/Math Linear Utilities/Rounding/Smooth Step Double Linear', 'Hypershade/Create/Math Linear Utilities/Rounding/Truncate Double Linear']}

import maya.cmds as cmds

out_nodes = {}
for t in ['ceilDL', 'clampRangeDL', 'floorDL', 'roundDL', 'smoothStepDL', 'truncateDL']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
