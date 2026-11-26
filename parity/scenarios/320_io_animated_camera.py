"""File interop: a camera keyed along X with its focal length keyed 35 -> 85."""
PARITY = {'import': ['fbx', 'abc'], 'reexport': ['fbx']}

import maya.cmds as cmds

cam, shape = cmds.camera()
cmds.setKeyframe(cam, at="translateX", t=1, v=0)
cmds.setKeyframe(cam, at="translateX", t=24, v=10)
cmds.setKeyframe(shape, at="focalLength", t=1, v=35)
cmds.setKeyframe(shape, at="focalLength", t=24, v=85)
cmds.currentTime(1)
cmds.select(clear=True)
