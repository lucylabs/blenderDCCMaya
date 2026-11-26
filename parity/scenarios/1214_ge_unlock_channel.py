"""Graph Editor > Curves > Unlock Channel after Lock Channel."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Unlock Channel', 'Dope Sheet/Channels/Unlock Channel']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(c, attribute="rotateY", t=10, v=90)
cmds.setAttr(c + ".rotateY", lock=True)
cmds.setAttr(c + ".rotateY", lock=False)
out_lock = cmds.getAttr(c + ".rotateY", lock=True)
