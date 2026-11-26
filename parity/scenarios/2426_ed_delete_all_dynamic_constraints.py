"""Edit > Delete All by Type > Dynamic Constraints (DeleteAllDynamicConstraints)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Dynamic Constraints']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.select(pl + ".vtx[0:4]")
mel.eval("nConstraintComponent")
dc = cmds.ls(type="dynamicConstraint")[0]
mel.eval("DeleteAllDynamicConstraints")
out_dc = cmds.ls(type="dynamicConstraint")
out_m = [cmds.getAttr(n + ".constraintMethod") for n in out_dc]
out_cr = [cmds.getAttr(n + ".connectionMethod") for n in out_dc]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
