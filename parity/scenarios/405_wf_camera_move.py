"""Workflow: camera move. Camera aimed at a locator (aim constraint, aim -Z), camera and target keyed, focal length
keyed; world position and rotation sampled."""
PARITY = {"tol": {"angle": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds

cam, cam_shape = cmds.camera(focalLength=35)
cam = cmds.rename(cam, "shotCam")
target = cmds.spaceLocator(n="shotCam_target")[0]
cmds.aimConstraint(target, cam, aimVector=(0, 0, -1), upVector=(0, 1, 0), worldUpType="vector", worldUpVector=(0, 1, 0))
cmds.setKeyframe(cam, attribute=["translateX", "translateY", "translateZ"], t=1, v=0)
cmds.setKeyframe(cam, attribute="translateZ", t=1, v=20)
cmds.setKeyframe(cam, attribute="translateY", t=1, v=5)
cmds.setKeyframe(cam, attribute="translateX", t=48, v=15)
cmds.setKeyframe(cam, attribute="translateZ", t=48, v=10)
cmds.setKeyframe(target, attribute="translateX", t=1, v=0)
cmds.setKeyframe(target, attribute="translateX", t=48, v=4)
shape = cmds.listRelatives(cam, shapes=True)[0]
cmds.setKeyframe(shape, attribute="focalLength", t=1, v=35)
cmds.setKeyframe(shape, attribute="focalLength", t=48, v=50)
out_samples = {}
for f in (1, 12, 24, 48):
    cmds.currentTime(f)
    out_samples[str(f)] = (cmds.xform(cam, q=True, ws=True, t=True) + cmds.xform(cam, q=True, ws=True, ro=True)
                           + [cmds.getAttr(shape + ".focalLength")])
cmds.currentTime(24)
