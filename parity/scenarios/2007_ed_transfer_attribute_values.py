"""Edit > Transfer Attribute Values (TransferAttributeValues): from the first selected cube to the second."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Transfer Attribute Values']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="src")[0]
b = cmds.polyCube(n="dst")[0]
cmds.move(1, 2, 3, a)
cmds.rotate(10, 20, 30, a)
cmds.addAttr(a, ln="speed", at="double", k=True)
cmds.setAttr(a + ".speed", 4.5)
cmds.select(a, b)
mel.eval("TransferAttributeValues")
out_t = cmds.getAttr(b + ".translate")
out_r = cmds.getAttr(b + ".rotate")
