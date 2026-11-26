"""nConstraint > Weld Adjacent Borders (nConstraintWeldBorders) of two side-by-side cloths."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nConstraint/Weld Adjacent Borders']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
p2 = cmds.polyPlane(n="cloth2", w=2, h=2, sx=4, sy=4)[0]
cmds.move(2, 2, 0, p2)
cmds.select(p2)
mel.eval("nClothCreate")
cmds.select(pl, p2)
mel.eval("nConstraintWeldBorders")
out_dc = cmds.ls(type="dynamicConstraint")
out_m = [cmds.getAttr(n + ".constraintMethod") for n in out_dc]
out_cr = [cmds.getAttr(n + ".connectionMethod") for n in out_dc]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
