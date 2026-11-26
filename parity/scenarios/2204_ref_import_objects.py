"""Reference Editor > File > Import Objects from Reference (file -importReference): the nodes become local."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Reference Editor/File/Import Objects from Reference']}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b14")
os.makedirs(D, exist_ok=True)
cmds.file(new=True, force=True)
b = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, b)
s = cmds.polySphere(n="ball")[0]
cmds.move(0, 2, 0, s)
cmds.file(rename=os.path.join(D, "r_import.ma"))
p = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(p, reference=True, namespace="prop")
rn = cmds.referenceQuery(p, referenceNode=True)
cmds.setAttr("prop:ball.translateY", 4)
cmds.file(p, importReference=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_refs = cmds.file(q=True, reference=True)
out_isref = cmds.referenceQuery("prop:box", isNodeReferenced=True)
out_ty = cmds.getAttr("prop:ball.translateY")
