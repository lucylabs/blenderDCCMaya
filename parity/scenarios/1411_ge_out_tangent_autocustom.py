"""Graph Editor > Tangents > Out Tangent > Auto > Auto Custom on the key at frame 8."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Tangents/Out Tangent/Auto/Auto Custom']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.keyTangent(c, attribute="translateY", t=(8, 8), outTangentType="autocustom")
out_itt = cmds.keyTangent(c, attribute="translateY", q=True, inTangentType=True)
out_ott = cmds.keyTangent(c, attribute="translateY", q=True, outTangentType=True)
out_samples = [cmds.getAttr(c + ".translateY", time=t) for t in (3, 6, 10, 12, 15, 20)]
