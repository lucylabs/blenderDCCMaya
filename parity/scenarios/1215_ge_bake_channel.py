"""Graph Editor > Curves > Bake Channel (bakeResults, sample 1) on a 3-key translateY, 1-12."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Bake Channel', 'Dope Sheet/Channels/Bake Channel']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (6, 4), (12, 1)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.bakeResults(c + ".translateY", t=(1, 12), sampleBy=1, simulation=False)
out_times = cmds.keyframe(c, attribute="translateY", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateY", q=True, valueChange=True)
