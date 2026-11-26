"""Graph Editor > Tangents > Break Tangents on frame 8, then its in angle set to 40."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Tangents/Break Tangents']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.keyTangent(c, attribute="translateY", t=(8, 8), lock=False)
cmds.keyTangent(c, attribute="translateY", t=(8, 8), inAngle=40)
out_lock = cmds.keyTangent(c, attribute="translateY", t=(8, 8), q=True, lock=True)
out_angles = cmds.keyTangent(c, attribute="translateY", t=(8, 8), q=True, inAngle=True, outAngle=True)
out_itt = cmds.keyTangent(c, attribute="translateY", q=True, inTangentType=True)
out_ott = cmds.keyTangent(c, attribute="translateY", q=True, outTangentType=True)
out_samples = [cmds.getAttr(c + ".translateY", time=t) for t in (3, 6, 10, 12, 15, 20)]
