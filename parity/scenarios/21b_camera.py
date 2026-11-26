"""camera command with defaults: names and default camera attributes."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

out_cam = cmds.camera()
out_focal = cmds.getAttr(out_cam[1] + ".focalLength")
out_coi = cmds.getAttr(out_cam[1] + ".centerOfInterest")
