"""Fields/Solvers > Create Barrier Constraint (CreateBarrierConstraint) of a rigid cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Create Barrier Constraint']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.move(0, 3, 0, b)
cmds.rigidBody(b, active=True)
cmds.select(b)
mel.eval("CreateBarrierConstraint")
out_rc = cmds.ls(type="rigidConstraint")
out_ct = [cmds.getAttr(n + ".constraintType") for n in out_rc]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
