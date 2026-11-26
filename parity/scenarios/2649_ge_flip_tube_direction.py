"""Generate > Flip Tube Direction (PfxFlipTubeDir) of a selected stroke."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Flip Tube Direction']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])
cmds.select(c)
mel.eval("AttachBrushToCurves")
st = sorted(cmds.ls(type="stroke"))
stt = cmds.listRelatives(st[0], parent=True)[0]
cmds.select(stt)
mel.eval("PfxFlipTubeDir")
b = cmds.listConnections(st[0] + ".brush")[0]
out_dir = cmds.getAttr(b + ".tubeDirection")
