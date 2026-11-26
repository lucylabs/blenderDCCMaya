"""Graph Editor > Curves > Lock Channel (setAttr -lock) on a keyed rotateY."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Lock Channel', 'Dope Sheet/Channels/Lock Channel']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(c, attribute="rotateY", t=10, v=90)
cmds.setAttr(c + ".rotateY", lock=True)
out_lock = cmds.getAttr(c + ".rotateY", lock=True)
