"""Deform > Pose Space Deformation > Create Pose Interpolator (CreatePoseInterpolator) on a selected joint."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Pose Space Deformation/Create Pose Interpolator']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
ja = cmds.joint(n="ja", p=(0, 0, 0))
jb = cmds.joint(n="jb", p=(0, 2, 0))
cmds.select(jb)
mel.eval("CreatePoseInterpolator")
out_nodes = sorted(cmds.ls(type="poseInterpolator"))
