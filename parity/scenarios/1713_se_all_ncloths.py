"""Select > All by Type > nCloths (SelectAllNCloths)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/nCloths']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
pl = cmds.polyPlane(n="cloth", sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("createNCloth 0")
cmds.select(c)
mel.eval("makeCollideNCloth")
cmds.select(clear=True)
mel.eval("SelectAllNCloths")
out_sel = sorted(cmds.ls(sl=True))
