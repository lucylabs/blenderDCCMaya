"""Maya ASCII: Slow and Fast tangents (keyTangent -itt slow / fast), and one key of each on an Auto curve"""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

c = cmds.polyCube(n="k")[0]
for at in ("ty", "tx", "tz"):
    for t, v in ((1, 0), (10, 4), (20, 1)):
        cmds.setKeyframe(c, at=at, t=t, v=v)
cmds.keyTangent(c, at="ty", itt="slow", ott="slow")
cmds.keyTangent(c, at="tx", itt="fast", ott="fast")
cmds.keyTangent(c, at="tz", t=(10, 10), itt="slow", ott="fast")
out_types = [cmds.keyTangent("k.ty", q=True, itt=True), cmds.keyTangent("k.tx", q=True, ott=True),
             cmds.keyTangent("k.tz", q=True, itt=True), cmds.keyTangent("k.tz", q=True, ott=True)]
out_angles = [round(a, 3) for a in cmds.keyTangent("k.ty", q=True, ia=True) + cmds.keyTangent("k.tx", q=True, oa=True)]
cmds.select(clear=True)
