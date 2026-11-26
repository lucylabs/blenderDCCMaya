"""Deform > Point On Curve (pointCurveConstraint, history on) on edit point 1 of a curve, locator moved."""
PARITY = {'limit': "one pivot per object (the locator's -p position becomes the kit's pivot)", 'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Deform/Point On Curve']}

import maya.cmds as cmds

crv = cmds.curve(n="crv", d=3, ep=[(0, 0, 0), (2, 0, 0), (4, 0, 0), (6, 0, 0)])
out_res = cmds.pointCurveConstraint(crv + ".ep[1]", ch=True)
cmds.move(0, 2, 0, out_res[0], relative=True)
