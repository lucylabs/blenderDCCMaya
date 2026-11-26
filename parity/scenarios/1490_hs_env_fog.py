"""Hypershade > Create > Volumetric Materials: envFog (shadingNode -asShader), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Volumetric Materials/Env Fog']}

import maya.cmds as cmds

out_nodes = {}
for t in ['envFog']:
    try:
        n = cmds.shadingNode(t, asShader=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
