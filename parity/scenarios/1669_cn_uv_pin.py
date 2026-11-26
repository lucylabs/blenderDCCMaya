"""Constrain > UV Pin (UVPin) on a selected face of a plane: a uvPin node and a pinned locator."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Constrain/UV Pin']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(n="p", w=4, h=4, sx=2, sy=2)[0]
cmds.move(1, 2, 0, p)
cmds.select(p + ".f[3]")
mel.eval("UVPin")
out_pins = cmds.ls(type="uvPin")
out_locs = sorted(cmds.listRelatives(cmds.ls(type="locator"), parent=True) or [])
