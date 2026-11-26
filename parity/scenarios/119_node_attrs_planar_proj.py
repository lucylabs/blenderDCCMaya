"""UV > Planar (md y) on a cube: polyPlanarProj1 keyable / Channel Box attributes in order with their values (for the kit's Channel Box INPUTS rows)."""
PARITY = {"issues": [454], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
node = cmds.polyPlanarProjection(cube + ".f[*]", md="y")[0]
out_node = node
out_keyable = cmds.listAttr(node, keyable=True) or []
out_channel_box = cmds.listAttr(node, channelBox=True) or []
out_values = {a: cmds.getAttr(node + "." + a) for a in out_keyable}
out_cb_values = {a: cmds.getAttr(node + "." + a) for a in out_channel_box}
