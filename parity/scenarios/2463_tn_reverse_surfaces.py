"""Toon > Reverse Surfaces (ReverseToonObjects) of a selected sphere: the normals reversed."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Toon/Reverse Surfaces'], 'dump': ['normals']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball", sx=6, sy=4)[0]
cmds.select(s)
mel.eval("ReverseToonObjects")
