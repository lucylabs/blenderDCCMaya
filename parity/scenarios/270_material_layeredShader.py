"""shadingNode layeredShader -asShader: name and every keyable attribute's default (listAttr -k order)."""
PARITY = {"issues": [475], "tol": {}}

import maya.cmds as cmds

out_name = cmds.shadingNode("layeredShader", asShader=True)
out_keyable = cmds.listAttr(out_name, keyable=True) or []
out_values = {}
for a in out_keyable:
    try:
        v = cmds.getAttr(out_name + "." + a)
        out_values[a] = v[0] if isinstance(v, list) and len(v) == 1 else v
    except Exception:
        out_values[a] = "unreadable"
