"""Shape Editor > Edit > Deselect All (ShapeEditorSelectNone: SelectNone; shapeEditor -e -cs shapePanel1) with the base mesh and the blend shape selected."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Edit/Deselect All']}

import maya.cmds as cmds
import maya.mel as mel

base = cmds.polyCube(n="base")[0]
ts = []
for i, (x, y) in enumerate(((0, 0.5), (0.5, 0), (0.3, 0.3))):
    t = cmds.duplicate(base, n="t%d" % i)[0]
    cmds.move(x, y, 0, t + ".vtx[%d]" % (3 + i), r=True)
    ts.append(t)
bs = cmds.blendShape(ts, base, n="bs")[0]
cmds.select(base, bs)
try:
    mel.eval("ShapeEditorSelectNone")
except RuntimeError:
    pass
out_sel = cmds.ls(sl=True)
