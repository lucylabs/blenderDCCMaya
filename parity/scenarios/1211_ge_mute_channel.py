"""Graph Editor > Curves > Mute Channel (mute) on a keyed translateX, sampled at frame 10."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Mute Channel', 'Dope Sheet/Channels/Mute Channel']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=20, v=10)
cmds.currentTime(5)
cmds.mute(c + ".translateX")
out_muted = cmds.mute(c + ".translateX", q=True)
cmds.currentTime(10)
out_tx = cmds.getAttr(c + ".translateX")
