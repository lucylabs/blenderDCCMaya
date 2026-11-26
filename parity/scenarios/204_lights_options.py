"""pointLight -i 2 -rgb 1 0.5 0.25 -n key; spotLight -ca 60 -p 5 -dro 2: attributes."""
PARITY = {"issues": [433, 481], "tol": {}}

import maya.cmds as cmds

key = cmds.pointLight(intensity=2, rgb=(1, 0.5, 0.25), n="key")
spot = cmds.spotLight(coneAngle=60, penumbra=5, dropOff=2)
out_key = key
out_spot = spot
out_key_color = cmds.getAttr(key + ".color")[0]
out_spot_cone = cmds.getAttr(spot + ".coneAngle")
out_parent = cmds.listRelatives(key, parent=True)
