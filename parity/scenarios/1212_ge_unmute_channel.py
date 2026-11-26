"""Graph Editor > Curves > Unmute Channel (mute -disable) after muting: animation plays again."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Unmute Channel', 'Dope Sheet/Channels/Unmute Channel']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=20, v=10)
cmds.mute(c + ".translateX")
cmds.mute(c + ".translateX", disable=True, force=True)
out_muted = cmds.mute(c + ".translateX", q=True)
cmds.currentTime(10)
out_tx = cmds.getAttr(c + ".translateX")
