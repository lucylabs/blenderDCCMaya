"""Create > Cameras > Stereo Camera (stereoCameraRig.createStereoCameraRig): the rig and its three cameras."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Cameras/Stereo Camera', 'Stereo/Create/Stereo Camera']}

import maya.cmds as cmds

cmds.loadPlugin("stereoCamera", quiet=True)
from maya.app.stereo import stereoCameraRig
r = stereoCameraRig.createStereoCameraRig()
out_r = r
out_cams = sorted(cmds.listRelatives(r[0], allDescendents=True, type="camera") or [])
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
