"""Select > All by Type > Wires (SelectAllWires)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Wires']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(n="p", w=4, h=4, sx=4, sy=4)[0]
w = cmds.curve(n="wcrv", d=1, p=[(-2, 0, 0), (2, 0, 0)])
cmds.wire(p, w=w, n="wr")
cmds.select(clear=True)
mel.eval("SelectAllWires")
out_sel = sorted(n for n in cmds.ls(sl=True) if n not in ("persp", "top", "front", "side"))
