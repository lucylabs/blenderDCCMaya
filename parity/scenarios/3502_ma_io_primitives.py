"""Maya ASCII: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs) (scene of 302_io_primitives)"""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

for i, (fn, kw) in enumerate([(cmds.polySphere, dict(sx=10, sy=8)), (cmds.polyCylinder, dict(sx=10)),
                              (cmds.polyCone, dict(sx=10)), (cmds.polyTorus, dict(sx=10, sy=6)),
                              (cmds.polyPlane, dict(sx=3, sy=2))]):
    ob = fn(**kw)[0]
    cmds.move(i * 3, 0, 0, ob)
cmds.select(clear=True)
