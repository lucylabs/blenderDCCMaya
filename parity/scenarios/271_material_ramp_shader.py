"""shadingNode rampShader -asShader: specularity, eccentricity, first colour / specular colour entries, colorInput."""
PARITY = {"issues": [475], "tol": {}}

import maya.cmds as cmds

out_name = cmds.shadingNode("rampShader", asShader=True)
out_values = {}
for a in ("specularity", "eccentricity", "color[0].color_Color", "color[0].color_Position",
          "specularColor[0].specularColor_Color", "colorInput"):
    v = cmds.getAttr(out_name + "." + a)
    out_values[a] = v[0] if isinstance(v, list) and len(v) == 1 else v
