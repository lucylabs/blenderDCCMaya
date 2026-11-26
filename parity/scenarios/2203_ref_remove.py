"""Reference Editor > Reference > Remove Reference (file -removeReference): nodes and namespace go."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Reference Editor/Reference/Remove Reference']}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b14")
os.makedirs(D, exist_ok=True)
cmds.file(new=True, force=True)
b = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, b)
s = cmds.polySphere(n="ball")[0]
cmds.move(0, 2, 0, s)
cmds.file(rename=os.path.join(D, "r_remove.ma"))
p = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(p, reference=True, namespace="prop")
rn = cmds.referenceQuery(p, referenceNode=True)
cmds.polyCone(n="cone")
cmds.file(p, removeReference=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_refs = cmds.file(q=True, reference=True)
out_ns = cmds.namespace(exists="prop")
