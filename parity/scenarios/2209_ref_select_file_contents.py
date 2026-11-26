"""Reference Editor > File > Select File Contents (select referenceQuery -nodes): the referenced transforms."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Reference Editor/File/Select File Contents'], 'limit': "the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1"}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b14")
os.makedirs(D, exist_ok=True)
cmds.file(new=True, force=True)
b = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, b)
s = cmds.polySphere(n="ball")[0]
cmds.move(0, 2, 0, s)
cmds.file(rename=os.path.join(D, "r_select.ma"))
p = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(p, reference=True, namespace="prop")
rn = cmds.referenceQuery(p, referenceNode=True)
cmds.polyCone(n="cone")
cmds.select(clear=True)
cmds.select(cmds.referenceQuery(rn, nodes=True))
out_sel = sorted(cmds.ls(sl=True, type="transform"))
cmds.select(out_sel)
