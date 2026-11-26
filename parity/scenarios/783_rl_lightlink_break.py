"""Lighting/Shading > Break Light Links (lightlink -b) on boxA: the light lights ballB only, boxA has no light."""
PARITY = {"issues": [101, 123], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]
lt = cmds.listRelatives(cmds.pointLight(n="key"), parent=True)[0]


def lit(light, **kw):
    return sorted(cmds.lightlink(q=True, light=light, shapes=False, transforms=True, sets=False, **kw) or [])

cmds.lightlink(b=True, light=lt, object=a)
out_lit = lit(lt)
out_lights_a = sorted(cmds.lightlink(q=True, object=a, shapes=False, transforms=True, sets=False) or [])
