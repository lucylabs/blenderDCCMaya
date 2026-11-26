"""Hypershade > Create > Particle Utilities: particleSamplerInfo (shadingNode -asUtility), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Particle Utilities/Particle Sampler']}

import maya.cmds as cmds

out_nodes = {}
for t in ['particleSamplerInfo']:
    try:
        n = cmds.shadingNode(t, asUtility=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
