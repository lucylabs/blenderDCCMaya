"""Create > Lights (point, spot, directional, ambient, area) with defaults: names, intensity, colour."""
PARITY = {"issues": [433, 479, 481], "tol": {}}

import maya.cmds as cmds

out_point = cmds.pointLight()
out_spot = cmds.spotLight()
out_dir = cmds.directionalLight()
out_amb = cmds.ambientLight()
out_area = cmds.shadingNode("areaLight", asLight=True)
out_intensity = [cmds.getAttr(n + ".intensity") for n in (out_point, out_spot, out_dir, out_amb)]
out_types = [cmds.nodeType(n) for n in (out_point, out_spot, out_dir, out_amb)]
