"""Deform > Jiggle > Jiggle Disk Cache (CreateDiskCache) of a jiggled, keyed cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Jiggle/Jiggle Disk Cache']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.setKeyframe(b, attribute="tx", t=1, v=0)
cmds.setKeyframe(b, attribute="tx", t=10, v=5)
cmds.playbackOptions(min=1, max=10)
cmds.deformer(b, type="jiggle")
cmds.select(b)
mel.eval("CreateDiskCache")
out_dc = cmds.ls(type="diskCache")
out_j = cmds.ls(type="jiggle")
