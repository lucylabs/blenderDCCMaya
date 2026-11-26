"""Graph Editor > Tangents > Free Tangent Length on a weighted curve, frame 8 in weight 3."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Tangents/Free Tangent Length']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.keyTangent(c, attribute="translateY", weightedTangents=True)
cmds.keyTangent(c, attribute="translateY", t=(8, 8), weightLock=False)
cmds.keyTangent(c, attribute="translateY", t=(8, 8), inWeight=3)
out_wl = cmds.keyTangent(c, attribute="translateY", t=(8, 8), q=True, weightLock=True)
out_itt = cmds.keyTangent(c, attribute="translateY", q=True, inTangentType=True)
out_ott = cmds.keyTangent(c, attribute="translateY", q=True, outTangentType=True)
out_samples = [cmds.getAttr(c + ".translateY", time=t) for t in (3, 6, 10, 12, 15, 20)]
