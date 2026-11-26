"""shadingNode openPBRSurface -asShader: name, key attribute defaults ("missing" = no such attribute) and every keyable default."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

out_name = cmds.shadingNode("openPBRSurface", asShader=True)
out_values = {}
for a in ("baseWeight", "baseColor", "specularWeight", "specularRoughness", "specularIOR", "coatWeight",
          "coatRoughness", "coatIOR", "fuzzWeight", "fuzzRoughness", "subsurfaceWeight", "subsurfaceRadius",
          "subsurfaceRadiusScale", "thinFilmIOR", "emissionLuminance"):
    try:
        v = cmds.getAttr(out_name + "." + a)
        out_values[a] = v[0] if isinstance(v, list) and len(v) == 1 else v
    except Exception as ex:          # attribute name not on this node type
        out_values[a] = "missing"
out_keyable = cmds.listAttr(out_name, keyable=True) or []
out_all_values = {}
for a in out_keyable:
    try:
        v = cmds.getAttr(out_name + "." + a)
        out_all_values[a] = v[0] if isinstance(v, list) and len(v) == 1 else v
    except Exception:
        out_all_values[a] = "unreadable"
