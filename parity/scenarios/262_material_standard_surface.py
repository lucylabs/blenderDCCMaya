"""shadingNode standardSurface -asShader twice: names and the defaults of key attributes."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

out_names = [cmds.shadingNode("standardSurface", asShader=True) for _ in range(2)]
out_values = {}
for node in out_names:
    for a in ("specularRoughness", "coatRoughness", "sheenRoughness", "subsurfaceRadius", "thinFilmIOR", "base",
              "baseColor", "specular"):
        v = cmds.getAttr(node + "." + a)
        out_values[node + "." + a] = v[0] if isinstance(v, list) and len(v) == 1 else v
