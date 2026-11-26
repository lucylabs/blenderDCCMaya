"""Deform > Solidify (Solidify, default options) on a plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Solidify']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="sheet", sx=2, sy=2)[0]
cmds.select(c)
mel.eval("Solidify")
out_def = cmds.ls(type="solidify")
