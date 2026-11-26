"""aiStandardSurface / aiStandardHair / aiToon / aiLayerShader: attributeQuery short name, type, hard and soft ranges, enum names of every attribute."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)


def ranges(n, attrs):
    """attributeQuery: short name, type, min / max / soft min / soft max, enum names of ``attrs`` on ``n``."""
    out = {}
    for a in attrs:
        r = [cmds.attributeQuery(a, node=n, shortName=True), cmds.attributeQuery(a, node=n, attributeType=True)]
        for e, v in (("minExists", "minimum"), ("maxExists", "maximum"), ("softMinExists", "softMin"),
                     ("softMaxExists", "softMax")):
            r.append(cmds.attributeQuery(a, node=n, **{v: True}) if cmds.attributeQuery(a, node=n, **{e: True})
                     else None)
        if r[1] == "enum":
            r.append(cmds.attributeQuery(a, node=n, listEnum=True))
        out[a] = r
    return out

for t in ("aiStandardSurface", "aiStandardHair", "aiToon", "aiLayerShader"):
    cmds.file(new=True, force=True)
    n = cmds.shadingNode(t, asShader=True)
    globals()["out_" + t] = ranges(n, [a for a in cmds.listAttr(n) if "." not in a])
