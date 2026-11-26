"""Display > Show > Follicles (ShowFollicles): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/Follicles']}

import maya.cmds as cmds
import maya.mel as mel

n = cmds.createNode("follicle")
tr = cmds.listRelatives(n, parent=True)
mel.eval("HideFollicles")
mel.eval("ShowFollicles")
out_v = [cmds.getAttr(t + ".visibility") for t in tr]
