"""Hypershade > Create > Environment Textures: envCube, envSphere (shadingNode -asTexture), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Environment Textures/Env Cube', 'Hypershade/Create/Environment Textures/Env Sphere']}

import maya.cmds as cmds

out_nodes = {}
for t in ['envCube', 'envSphere']:
    try:
        n = cmds.shadingNode(t, asTexture=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
