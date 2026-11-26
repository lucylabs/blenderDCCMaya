"""Arnold attributes MtoA adds to Maya's own shaders and shading group (standardSurface, openPBRSurface, lambert, blinn, shadingEngine aiCustomAOVs, file, displacementShader); set aiSubsurfaceType / aiEnableMatte."""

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
for t, how in (("standardSurface", "asShader"), ("openPBRSurface", "asShader"), ("lambert", "asShader"),
               ("blinn", "asShader"), ("file", "asTexture"), ("displacementShader", "asShader")):
    n = cmds.shadingNode(t, **{how: True})
    out_tables[t] = ai_attrs(n)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name="customSG")
out_tables["shadingEngine"] = ai_attrs(sg)
ss = cmds.ls(type="standardSurface")[-1]
cmds.setAttr(ss + ".aiSubsurfaceType", 0)
cmds.setAttr(ss + ".aiEnableMatte", True)
out_set = [cmds.getAttr(ss + ".aiSubsurfaceType"), cmds.getAttr(ss + ".aiEnableMatte")]
