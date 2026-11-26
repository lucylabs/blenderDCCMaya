"""Trax Editor > Create > Constraint Clip (CreateConstraintClip, default options) of a point-constrained cube in a character."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Create/Constraint Clip']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
l = cmds.spaceLocator(n="drv")[0]
cmds.pointConstraint(l, c)
ch = cmds.character(c + ".translateX", c + ".translateY", c + ".translateZ", n="char1")
cmds.select(c)
mel.eval("CreateConstraintClip")
out_all = cmds.clip(q=True, allClips=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
