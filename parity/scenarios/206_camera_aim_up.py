"""Create > Cameras > Camera, Aim and Up (CreateCameraAimUp): nodes and the camera's rotation after moving the up locator."""
PARITY = {"issues": [299, 468], "tol": {}}

import maya.cmds as cmds

import maya.mel as mel

mel.eval("CreateCameraAimUp")
out_transforms = sorted(t for t in cmds.ls(type="transform") if t not in ("persp", "top", "front", "side"))
cmds.move(0, 0, 10, "camera1", r=True)
cmds.move(3, 5, 0, "camera1_up")
out_cam_ro = cmds.xform("camera1", q=True, ws=True, ro=True)
