"""Select > All by Type > Dynamic Constraints (SelectAllDynamicConstraints)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Dynamic Constraints']}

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
cmds.select(clear=True)
mel.eval("SelectAllDynamicConstraints")
out_sel = cmds.ls(sl=True)
