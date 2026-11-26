"""Two lights, break key -> boxA only: boxA lit by fill only, ballB by both."""
PARITY = {"issues": [101, 123], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]
lt = cmds.listRelatives(cmds.pointLight(n="key"), parent=True)[0]


def lit(light, **kw):
    return sorted(cmds.lightlink(q=True, light=light, shapes=False, transforms=True, sets=False, **kw) or [])

fill = cmds.listRelatives(cmds.directionalLight(n="fill"), parent=True)[0]
cmds.lightlink(b=True, light=lt, object=a)
out_lights_a = sorted(cmds.lightlink(q=True, object=a, shapes=False, transforms=True, sets=False) or [])
out_lights_b = sorted(cmds.lightlink(q=True, object=b, shapes=False, transforms=True, sets=False) or [])
out_lit_fill = lit(fill)
