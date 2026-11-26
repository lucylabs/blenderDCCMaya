"""Modify > Evaluate Nodes > Rigid Bodies off (DisableRigidBodies), then on again (EnableRigidBodies): node state."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/Rigid Bodies']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
n = cmds.rigidBody(b, active=True, n="rb1")
mel.eval("DisableRigidBodies")
out_off = cmds.getAttr(n + ".nodeState")
mel.eval("EnableRigidBodies")
out_on = cmds.getAttr(n + ".nodeState")
