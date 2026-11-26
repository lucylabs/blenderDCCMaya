"""Hypershade > Create > Camera (Create > Cameras > Camera): a default camera."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Camera']}

import maya.cmds as cmds

out_cam = cmds.camera()
out_fl = cmds.getAttr(out_cam[1] + ".focalLength")
