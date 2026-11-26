"""nConstraint > Attract to Matching Mesh (nConstraintAttractToMatch) on a cloth plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nConstraint/Attract to Matching Mesh']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
r = cmds.polyPlane(n="match", w=2, h=2, sx=4, sy=4)[0]
cmds.select(pl, r)
mel.eval("nConstraintAttractToMatch")
out_dc = cmds.ls(type="dynamicConstraint")
out_m = [cmds.getAttr(n + ".constraintMethod") for n in out_dc]
out_cr = [cmds.getAttr(n + ".connectionMethod") for n in out_dc]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
