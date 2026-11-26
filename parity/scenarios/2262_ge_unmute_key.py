"""Graph Editor / Dope Sheet > Keys > Unmute Key (mute -disable) after Mute Key: the curve plays again."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Keys/Unmute Key', 'Dope Sheet/Keys/Unmute Key']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 1), (15, 4), (20, 6)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
    cmds.setKeyframe(b, at="ty", t=t, v=v * 2)
cmds.currentTime(10)
cmds.currentTime(5)
cmds.mute(b + ".translateX")
cmds.mute(b + ".translateX", disable=True, force=True)
cmds.currentTime(20)
out_tx = cmds.getAttr(b + ".translateX")
out_m = cmds.mute(b + ".translateX", q=True)
