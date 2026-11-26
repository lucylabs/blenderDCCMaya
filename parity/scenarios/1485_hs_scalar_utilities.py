"""Hypershade > Create > Scalar Utilities: floatComposite, floatConstant, floatCorrect, floatMath, unitConversion (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Scalar Utilities/Float Composite', 'Hypershade/Create/Scalar Utilities/Float Constant', 'Hypershade/Create/Scalar Utilities/Float Correct', 'Hypershade/Create/Scalar Utilities/Float Math', 'Hypershade/Create/Scalar Utilities/Unit Conversion']}

import maya.cmds as cmds

cmds.loadPlugin("lookdevKit", quiet=True)
out_nodes = {}
for t in ['floatComposite', 'floatConstant', 'floatCorrect', 'floatMath', 'unitConversion']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
