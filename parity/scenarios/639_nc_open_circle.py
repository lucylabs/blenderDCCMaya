"""Open/Close on a periodic circle (closeCurve opens it): form open, CVs kept."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

c = cmds.circle(nr=(0, 1, 0), r=2, n='ring')[0]
cmds.closeCurve(c, ps=1, rpo=True)
out_form = cmds.getAttr(c + '.form')
out_spans = cmds.getAttr(c + '.spans')
