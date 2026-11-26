"""nHair > Transplant Hair (TransplantHair, default options): the hair system, then a new surface."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Transplant Hair']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("CreateHair")
hs = cmds.ls(type="hairSystem")[0]
p2 = cmds.polyPlane(n="scalp2", w=2, h=2, sx=2, sy=2)[0]
cmds.move(3, 0, 0, p2)
cmds.select(hs, p2)
mel.eval("TransplantHair")
out_f = len(cmds.ls(type="follicle"))
out_par = sorted(set(cmds.listConnections(f + ".inputMesh", shapes=True)[0] for f in cmds.ls(type="follicle") if cmds.listConnections(f + ".inputMesh")))
