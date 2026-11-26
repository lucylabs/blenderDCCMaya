"""Modify > Snap Align Objects > Position Along Curve (PositionAlongCurve, defaults) of three cubes on a curve."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Snap Align Objects/Position Along Curve']}

import maya.cmds as cmds
import maya.mel as mel

crv = cmds.curve(d=1, p=[(0, 0, 0), (10, 0, 0)], n="crv")
objs = [cmds.polyCube(n="c%d" % i)[0] for i in range(3)]
cmds.select(objs + [crv])
mel.eval("PositionAlongCurve")
out_t = [cmds.xform(o, q=True, ws=True, t=True) for o in objs]
