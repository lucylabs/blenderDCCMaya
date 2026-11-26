"""Reference Editor > Reference > Load Related References after unloading: the nodes are back."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Reference Editor/Reference/Load Related References'], 'limit': "the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1"}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b14")
os.makedirs(D, exist_ok=True)
cmds.file(new=True, force=True)
b = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, b)
s = cmds.polySphere(n="ball")[0]
cmds.move(0, 2, 0, s)
cmds.file(rename=os.path.join(D, "r_ldrel.ma"))
p = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(p, reference=True, namespace="prop")
rn = cmds.referenceQuery(p, referenceNode=True)
cmds.select("prop:ball")
r = cmds.referenceQuery(cmds.ls(sl=True)[0], referenceNode=True)
cmds.file(unloadReference=r)
cmds.file(loadReference=r)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_loaded = cmds.referenceQuery(rn, isLoaded=True)
out_refs = len(cmds.file(q=True, reference=True))
