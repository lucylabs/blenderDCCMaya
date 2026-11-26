"""Hypershade > Create > Color Utilities: channels, colorComposite, colorConstant, colorCorrect, colorMath (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Color Utilities/Channels', 'Hypershade/Create/Color Utilities/Color Composite', 'Hypershade/Create/Color Utilities/Color Constant', 'Hypershade/Create/Color Utilities/Color Correct', 'Hypershade/Create/Color Utilities/Color Math']}

import maya.cmds as cmds

cmds.loadPlugin("lookdevKit", quiet=True)
out_nodes = {}
for t in ['channels', 'colorComposite', 'colorConstant', 'colorCorrect', 'colorMath']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
