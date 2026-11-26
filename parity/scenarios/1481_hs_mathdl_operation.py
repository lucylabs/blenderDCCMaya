"""Hypershade > Create > Math Linear Utilities > Operation: absoluteDL, addDL, averageDL, divideDL, inverseLerpDL, lerpDL, logDL, moduloDL, multDL, multiplyDL, powerDL, subtractDL, sumDL (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Operation/Absolute Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Add Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Average Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Divide Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Inverse Lerp Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Lerp Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Log Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Modulo Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Mult Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Multiply Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Power Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Subtract Double Linear', 'Hypershade/Create/Math Linear Utilities/Operation/Sum Double Linear']}

import maya.cmds as cmds

out_nodes = {}
for t in ['absoluteDL', 'addDL', 'averageDL', 'divideDL', 'inverseLerpDL', 'lerpDL', 'logDL', 'moduloDL', 'multDL', 'multiplyDL', 'powerDL', 'subtractDL', 'sumDL']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
