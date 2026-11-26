"""Stereo > Make Links (MakeStereoLinks): a stereo rig and a camera set selected."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Stereo/Make Links']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("stereoCamera", quiet=True)
from maya.app.stereo import stereoCameraRig
rig = stereoCameraRig.createStereoCameraRig("StereoCamera")
cs = cmds.createNode("cameraSet", n="camSet")
cmds.select(rig[0], cs)
mel.eval("MakeStereoLinks")
out_cs = sorted(cmds.ls(type="cameraSet"))
out_l = sorted(cmds.listConnections(rig[0], type="cameraSet") or [])
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
