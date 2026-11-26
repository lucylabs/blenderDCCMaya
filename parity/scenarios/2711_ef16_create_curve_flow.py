"""Effects > Flow > Create Curve Flow (CurveFlow, default options) along a selected curve."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Effects/Flow/Create Curve Flow'],
          'limit': "the rig (circles and locators on the curve with their point / tangent constraints, groups and pivots, "
                   "copy, shell, goal, emitter, particle, selection) matches; Maya's six control locators are underworld "
                   "nodes in the copied curve's parameter space (superDuplicatedCurveShape1->Flow_controlLocator_N), "
                   "which Blender has no counterpart for (here children of the copy), and SelectionLocal's offset "
                   "(0.18, 0.71, -0.61) has no documented source (the kit leaves it at 0)"}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (2, 2, 0), (4, 0, 0), (6, 2, 0)])
cmds.select(c)
mel.eval("CurveFlow")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
