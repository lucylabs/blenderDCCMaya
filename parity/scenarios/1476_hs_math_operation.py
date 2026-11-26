"""Hypershade > Create > Math Utilities > Operation: average, inverseLerp, log, modulo, power, subtract (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Operation/Average', 'Hypershade/Create/Math Utilities/Operation/Inverse Lerp', 'Hypershade/Create/Math Utilities/Operation/Log', 'Hypershade/Create/Math Utilities/Operation/Modulo', 'Hypershade/Create/Math Utilities/Operation/Power', 'Hypershade/Create/Math Utilities/Operation/Subtract']}

import maya.cmds as cmds

out_nodes = {}
for t in ['average', 'inverseLerp', 'log', 'modulo', 'power', 'subtract']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
