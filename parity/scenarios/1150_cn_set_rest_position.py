"""Constrain > Set Rest Position (SetRestPosition) on a parent-constrained cube moved away from its target."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Constrain/Set Rest Position']}

import maya.cmds as cmds
import maya.mel as mel

t = cmds.spaceLocator(n="tgt")[0]
c = cmds.polyCube(n="box")[0]
cmds.move(2, 1, 0, t)
con = cmds.parentConstraint(t, c, mo=True)[0]
cmds.select(c)
mel.eval("SetRestPosition")
out_rest = cmds.getAttr(con + ".restTranslate")[0]
