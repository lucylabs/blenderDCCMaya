"""Deform > Soft Modification (softMod -falloffRadius 2 -falloffCenter 0 2 0) handle moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Soft Modification Tool', 'Modify/Transformation Tools/Soft Modification Tool']}

import maya.cmds as cmds

b = cmds.polyCube(w=2, h=4, d=2, sx=2, sy=4, sz=2, n="box")[0]
sm, hd = cmds.softMod(b, falloffRadius=2, falloffCenter=(0, 2, 0))
cmds.move(0, 1, 0, hd, r=True)
