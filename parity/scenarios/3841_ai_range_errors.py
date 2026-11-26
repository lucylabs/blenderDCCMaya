"""aiStandardSurface / aiImage: setAttr past a hard maximum / below a hard minimum (an error, value kept), past a soft maximum (allowed), an enum past its last value, short names (base_color, specular_roughness)."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

n = cmds.shadingNode("aiStandardSurface", asShader=True)
out_errors = []
for a, v in (("base", 2.0), ("base", -1.0), ("specularRoughness", 1.5), ("subsurfaceType", 5),
             ("emission", 4.0), ("specularIOR", 10.0), ("coatIOR", 0.5), ("thinFilmThickness", 5000.0)):
    try:
        cmds.setAttr(n + "." + a, v)
        out_errors.append([a, v, "ok", cmds.getAttr(n + "." + a)])
    except RuntimeError:
        out_errors.append([a, v, "error", cmds.getAttr(n + "." + a)])
cmds.setAttr(n + ".base_color", 0.1, 0.2, 0.3)
cmds.setAttr(n + ".specular_roughness", 0.7)
out_short = [cmds.getAttr(n + ".baseColor"), cmds.getAttr(n + ".specularRoughness"),
             cmds.getAttr(n + ".base_color"), cmds.getAttr(n + ".specular_roughness")]
img = cmds.shadingNode("aiImage", asTexture=True)
cmds.setAttr(img + ".filename", "textures/brick.png", type="string")
cmds.setAttr(img + ".multiply", 0.5, 0.5, 0.5)
out_image = [cmds.getAttr(img + ".filename"), cmds.getAttr(img + ".multiply"), cmds.getAttr(img + ".colorSpace"),
             cmds.getAttr(img + ".uvset"), cmds.getAttr(img + ".filter"), cmds.getAttr(img + ".swrap")]
