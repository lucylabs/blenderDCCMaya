"""Edit > Delete All by Type > Wires (DeleteAllWires)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Wires']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(n="p", w=4, h=4, sx=8, sy=8)[0]
w = cmds.curve(n="wcrv", d=1, p=[(-2, 0, 0), (2, 0, 0)])
cmds.wire(p, w=w)
cmds.move(0, 1, 0, w)
mel.eval("DeleteAllWires")
out_left = sorted(cmds.ls(dag=True, transforms=True))
