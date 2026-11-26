"""Select > Similar (SelectSimilar) with a cube selected among cubes, a sphere and a locator."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Similar']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
cmds.polyCube(n="boxB")
cmds.polySphere(n="ball")
cmds.spaceLocator(n="loc")
cmds.select(a)
mel.eval("SelectSimilar")
out_sel = sorted(cmds.ls(sl=True))
