"""Display > Show > Show Deformers/Wrap Influences (ShowWrapInfluences): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/Show Deformers/Wrap Influences']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="box", sx=2, sy=2, sz=2)[0]
w = cmds.polyCube(n="drv", w=2, h=2, d=2)[0]
cmds.select(a, w)
mel.eval("CreateWrap")
tr = [w]
mel.eval("HideWrapInfluences")
mel.eval("ShowWrapInfluences")
out_v = [cmds.getAttr(t + ".visibility") for t in tr]
