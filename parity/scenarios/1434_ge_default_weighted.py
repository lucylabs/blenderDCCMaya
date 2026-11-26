"""Graph Editor > Curves > Default Tangent Weight > Weighted Tangents (keyTangent -g -wt 1), then keys set."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Default Tangent Weight/Weighted Tangents']}

import maya.cmds as cmds

cmds.keyTangent(g=True, weightedTangents=True)
c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
out_wt = cmds.keyTangent(c, attribute="translateY", q=True, weightedTangents=True)
out_itt = cmds.keyTangent(c, attribute="translateY", q=True, inTangentType=True)
out_ott = cmds.keyTangent(c, attribute="translateY", q=True, outTangentType=True)
out_samples = [cmds.getAttr(c + ".translateY", time=t) for t in (3, 6, 10, 12, 15, 20)]
cmds.keyTangent(g=True, weightedTangents=False)   # Maya keeps the default in its prefs: restore it
