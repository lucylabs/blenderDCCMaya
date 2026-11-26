"""Hypershade > Create > 2D Textures: simplexNoise (shadingNode -asTexture), node names and types."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/2D Textures/Simplex Noise']}

import maya.cmds as cmds

cmds.loadPlugin("lookdevKit", quiet=True)
out_nodes = {}
for t in ['simplexNoise']:
    try:
        n = cmds.shadingNode(t, asTexture=True)
        out_nodes[t] = [n, cmds.nodeType(n)]
    except Exception:
        out_nodes[t] = "error"
