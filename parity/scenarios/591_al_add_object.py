"""animLayer -edit -addSelectedObjects: a cube's keyable channels join the layer (animLayer -q -attribute)."""
PARITY = {"issues": [111, 143], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.select(c)
lay = cmds.animLayer("layerA", addSelectedObjects=True)
out_attrs = sorted(cmds.animLayer(lay, q=True, attribute=True) or [])
out_layers = cmds.animLayer([c + ".translateX"], q=True, affectedLayers=True)
