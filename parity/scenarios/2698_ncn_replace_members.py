"""nConstraint > Replace Members (nConstraintReplaceMembers) with two other vertices."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nConstraint/Replace Members']}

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
cmds.select("dynamicConstraint1", pl + ".vtx[20:21]")
mel.eval("nConstraintReplaceMembers")
cmds.select("dynamicConstraint1")
mel.eval("nConstraintSelectMembers")
out_mem = cmds.ls(sl=True, flatten=True)
