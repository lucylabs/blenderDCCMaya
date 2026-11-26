"""Graph Editor > Curves > Weighted Tangents, then frame 8's weights set to 8."""
PARITY = {'limit': 'Blender scales a Bezier handle that reaches past the neighbouring key down (BKE_fcurve_correct_bezpart); Maya keeps it', 'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Weighted Tangents']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.keyTangent(c, attribute="translateY", weightedTangents=True)
cmds.keyTangent(c, attribute="translateY", t=(8, 8), weightLock=False)
cmds.keyTangent(c, attribute="translateY", t=(8, 8), inWeight=8, outWeight=8)
out_w = cmds.keyTangent(c, attribute="translateY", q=True, weightedTangents=True)
out_itt = cmds.keyTangent(c, attribute="translateY", q=True, inTangentType=True)
out_ott = cmds.keyTangent(c, attribute="translateY", q=True, outTangentType=True)
out_samples = [cmds.getAttr(c + ".translateY", time=t) for t in (3, 6, 10, 12, 15, 20)]
