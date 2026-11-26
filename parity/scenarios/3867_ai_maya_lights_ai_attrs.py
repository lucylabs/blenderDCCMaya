"""Arnold attributes on Maya's lights (point, spot, directional, area, volume, ambient): ai* names, defaults (aiExposure, aiSamples, aiNormalize, aiRadius, aiAngle ...) and setAttr."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)


def ai_attrs(n):
    """The Arnold (ai*) attributes MtoA adds to Maya node ``n``: [names, {name: [type, value]}, keyable ai names]."""
    names = [a for a in (cmds.listAttr(n) or []) if a.startswith("ai")]
    values = {}
    for a in names:
        if "." in a:
            continue
        try:
            values[a] = [cmds.getAttr(n + "." + a, type=True), cmds.getAttr(n + "." + a)]
        except Exception:
            values[a] = "error"
    return [names, values, [a for a in (cmds.listAttr(n, keyable=True) or []) if a.startswith("ai")]]

out_tables = {}
for t, fn in (("pointLight", lambda: cmds.pointLight()), ("spotLight", lambda: cmds.spotLight()),
              ("directionalLight", lambda: cmds.directionalLight()),
              ("areaLight", lambda: cmds.shadingNode("areaLight", asLight=True)),
              ("volumeLight", lambda: cmds.shadingNode("volumeLight", asLight=True)),
              ("ambientLight", lambda: cmds.ambientLight())):
    n = fn()
    if cmds.nodeType(n) == "transform":
        n = cmds.listRelatives(n, s=True)[0]
    out_tables[t] = ai_attrs(n)
pl = cmds.ls(type="pointLight")[0]
sl = cmds.ls(type="spotLight")[0]
dl = cmds.ls(type="directionalLight")[0]
al = cmds.ls(type="areaLight")[0]
for n, a, v in ((pl, "aiExposure", 2.0), (pl, "aiRadius", 0.5), (pl, "aiSamples", 4), (pl, "aiNormalize", False),
                (sl, "aiExposure", 1.5), (sl, "aiRoundness", 0.3), (sl, "aiLensRadius", 0.2), (dl, "aiAngle", 1.5),
                (dl, "aiExposure", 0.5), (al, "aiExposure", 4.0), (al, "aiSpread", 0.25), (al, "aiNormalize", False)):
    cmds.setAttr(n + "." + a, v)
out_set = [cmds.getAttr(n + "." + a) for n, a in ((pl, "aiExposure"), (pl, "aiRadius"), (pl, "aiSamples"),
                                                   (pl, "aiNormalize"), (sl, "aiRoundness"), (sl, "aiLensRadius"),
                                                   (dl, "aiAngle"), (al, "aiSpread"), (al, "aiNormalize"))]
