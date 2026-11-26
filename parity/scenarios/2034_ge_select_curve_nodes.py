"""Graph Editor > Edit > Select Curve Nodes (select the animCurves of the keyed object)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Edit/Select Curve Nodes']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (10, 5)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
    cmds.setKeyframe(b, at="ry", t=t, v=v * 9)
cv = sorted(cmds.keyframe(b, q=True, name=True))
cmds.select(cmds.keyframe(b, q=True, name=True))
out_sel = sorted(cmds.ls(sl=True))
out_types = sorted(set(cmds.nodeType(n) for n in out_sel))
