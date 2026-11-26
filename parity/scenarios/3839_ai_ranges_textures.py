"""aiImage / aiNoise / aiRampRgb / aiColorCorrect / aiRange / aiNormalMap / aiBump2d / aiTriplanar / aiCellNoise / aiCurvature / aiAmbientOcclusion / aiFacingRatio / aiUserDataColor: attributeQuery ranges, short names, enums."""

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

for t, how in (("aiImage", "asTexture"), ("aiNoise", "asTexture"), ("aiRampRgb", "asUtility"),
               ("aiColorCorrect", "asUtility"), ("aiRange", "asUtility"), ("aiNormalMap", "asUtility"),
               ("aiBump2d", "asUtility"), ("aiTriplanar", "asTexture"), ("aiCellNoise", "asTexture"),
               ("aiCurvature", "asTexture"), ("aiAmbientOcclusion", "asShader"), ("aiFacingRatio", "asUtility"),
               ("aiUserDataColor", "asUtility")):
    cmds.file(new=True, force=True)
    n = cmds.shadingNode(t, **{how: True})
    globals()["out_" + t] = ranges(n, [a for a in cmds.listAttr(n) if "." not in a])
