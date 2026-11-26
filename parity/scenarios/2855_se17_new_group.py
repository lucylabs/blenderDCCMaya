"""Shape Editor > Edit > Group (ShapeEditorNewGroup: blendShapeCreateGroupForSelected) with a blend shape selected."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Edit/Group']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="base")[0]
t1 = cmds.polyCube(n="tgt")[0]
t2 = cmds.polyCube(n="tgt2")[0]
bs = cmds.blendShape(t1, t2, b, n="bs1")[0]
cmds.select(bs)
mel.eval("ShapeEditorNewGroup")
out_td = [(i, cmds.getAttr(bs + ".targetDirectory[%d].directoryName" % i), cmds.getAttr(bs + ".targetDirectory[%d].childIndices" % i), cmds.getAttr(bs + ".targetDirectory[%d].parentIndex" % i)) for i in cmds.getAttr(bs + ".targetDirectory", multiIndices=True) or []]
out_pd = [cmds.getAttr(bs + ".parentDirectory[%d]" % i) for i in cmds.getAttr(bs + ".parentDirectory", multiIndices=True) or []]
out_sel = cmds.ls(sl=True)
