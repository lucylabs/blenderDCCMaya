"""Select > All (SelectAll) with a cube, a sphere and a locator."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/All']}

import maya.cmds as cmds
import maya.mel as mel

cmds.polyCube(n="box")
cmds.polySphere(n="ball")
cmds.spaceLocator(n="loc")
cmds.select(clear=True)
mel.eval("SelectAll")
out_sel = sorted(cmds.ls(sl=True))
