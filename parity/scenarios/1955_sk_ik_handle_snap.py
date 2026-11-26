"""Skeleton > Enable IK Handle Snap (ToggleIKHandleSnap: ikSystem -snap) toggled off, then on again."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skeleton/Enable IK Handle Snap']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("ToggleIKHandleSnap")
out_off = cmds.ikSystem(q=True, snap=True)
mel.eval("ToggleIKHandleSnap")
out_on = cmds.ikSystem(q=True, snap=True)
