"""Create > Cameras > Camera and Aim (CreateCameraAim): the group, the aim locator and the camera's rotation after the aim moves."""
PARITY = {"issues": [299, 468], "tol": {}}

import maya.cmds as cmds

import maya.mel as mel

mel.eval("CreateCameraAim")
out_transforms = sorted(t for t in cmds.ls(type="transform") if t not in ("persp", "top", "front", "side"))
cmds.move(0, 0, 10, "camera1", r=True)
cmds.move(5, 2, 0, "camera1_aim")
out_cam_ws = cmds.xform("camera1", q=True, ws=True, t=True)
out_cam_ro = cmds.xform("camera1", q=True, ws=True, ro=True)
