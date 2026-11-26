"""Reference Editor > Proxy > Reload Proxy as > lo (proxySwitch <proxy ref node>): the sphere proxy loaded instead of the cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Reference Editor/Proxy/Reload Proxy as'], 'limit': "the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polySphere1), Maya's is prop:polySphere1"}

import maya.cmds as cmds
import maya.mel as mel

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b17")
os.makedirs(D, exist_ok=True)
cmds.file(new=True, force=True)
b = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, b)
cmds.file(rename=os.path.join(D, "px_hi.ma"))
hi = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
s = cmds.polySphere(n="ball")[0]
cmds.move(0, 2, 0, s)
cmds.file(rename=os.path.join(D, "px_lo.ma"))
lo = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(hi, reference=True, namespace="prop")
rn = cmds.referenceQuery(hi, referenceNode=True)
mel.eval('proxyAdd "%s" "%s" "lo"' % (rn, lo))
mel.eval('proxySwitch "proploRN"')
out_refs = sorted((r, cmds.referenceQuery(r, isLoaded=True), cmds.getAttr(r + ".proxyTag"), os.path.splitext(os.path.basename(cmds.referenceQuery(r, filename=True, withoutCopyNumber=True)))[0]) for r in cmds.ls(type="reference") if r != "sharedReferenceNode")
out_pm = cmds.ls(type="proxyManager")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
