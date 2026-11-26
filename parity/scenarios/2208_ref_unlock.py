"""Reference Editor > Reference > Unlock Reference (unload, .locked off, load) of a locked reference: setAttr works."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Reference Editor/Reference/Unlock Reference'], 'limit': "the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1"}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b14")
os.makedirs(D, exist_ok=True)
cmds.file(new=True, force=True)
b = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, b)
s = cmds.polySphere(n="ball")[0]
cmds.move(0, 2, 0, s)
cmds.file(rename=os.path.join(D, "r_unlock.ma"))
p = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(p, reference=True, namespace="prop")
rn = cmds.referenceQuery(p, referenceNode=True)
cmds.file(unloadReference=rn)
cmds.setAttr(rn + ".locked", 1)
cmds.file(loadReference=rn)
cmds.file(unloadReference=rn)
cmds.setAttr(rn + ".locked", 0)
cmds.file(loadReference=rn)
out_locked = cmds.getAttr(rn + ".locked")
try:
    cmds.setAttr("prop:box.translateX", 3)
    out_err = False
except RuntimeError:
    out_err = True
out_tx = cmds.getAttr("prop:box.translateX")
