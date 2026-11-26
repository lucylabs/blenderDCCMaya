"""Maya ASCII: a referenced .ma (namespace prop) whose cube is moved: file -r and the reference node's setAttr edit"""
PARITY = {'limit': "the kit's referenced mesh is the source file's data: its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1", 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "ma_ref")
os.makedirs(D, exist_ok=True)
cmds.file(new=True, force=True)
b = cmds.polyCube(n="refbox")[0]
cmds.move(0, 1, 0, b)
cmds.file(rename=os.path.join(D, "r3557.ma"))
p = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(p, reference=True, namespace="prop")
cmds.move(2, 1, 0, "prop:refbox")
cmds.polySphere(n="own")
cmds.select(clear=True)
