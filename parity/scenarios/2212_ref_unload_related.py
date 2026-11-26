"""Reference Editor > Reference > Unload Related References (the reference of the selected object)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Reference Editor/Reference/Unload Related References']}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b14")
os.makedirs(D, exist_ok=True)
cmds.file(new=True, force=True)
b = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, b)
s = cmds.polySphere(n="ball")[0]
cmds.move(0, 2, 0, s)
cmds.file(rename=os.path.join(D, "r_unrel.ma"))
p = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(p, reference=True, namespace="prop")
rn = cmds.referenceQuery(p, referenceNode=True)
cmds.select("prop:ball")
cmds.file(unloadReference=cmds.referenceQuery(cmds.ls(sl=True)[0], referenceNode=True))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_loaded = cmds.referenceQuery(rn, isLoaded=True)
out_refs = len(cmds.file(q=True, reference=True))
