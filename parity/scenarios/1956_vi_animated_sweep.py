"""Visualize > Create Animated Sweep (AnimationSweep: performAnimSweep, defaults) of a keyed curve."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Visualize/Create Animated Sweep'], 'dump': ['nurbs']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="crv", d=1, p=[(0, 0, 0), (1, 0, 0)])
cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
cmds.setKeyframe(c, attribute="translateY", t=10, v=5)
cmds.select(c)
mel.eval("AnimationSweep")
out_srf = cmds.ls(type="nurbsSurface")
out_sel = cmds.ls(sl=True)
