"""Edit Mesh > Bevel (menu defaults) on a cube edge: polyBevel1 keyable / Channel Box attributes in order with their values (for the kit's Channel Box INPUTS rows)."""
PARITY = {"issues": [454], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
node = cmds.polyBevel3(cube + ".e[1]", fraction=0.5, offsetAsFraction=True, autoFit=True, depth=1, mitering=0, miterAlong=0, chamfer=True, segments=1, worldSpace=True, smoothingAngle=30, subdivideNgons=True, mergeVertices=True, mergeVertexTolerance=0.0001, miteringAngle=180, angleTolerance=180, ch=1)[0]
out_node = node
out_keyable = cmds.listAttr(node, keyable=True) or []
out_channel_box = cmds.listAttr(node, channelBox=True) or []
out_values = {a: cmds.getAttr(node + "." + a) for a in out_keyable}
out_cb_values = {a: cmds.getAttr(node + "." + a) for a in out_channel_box}
