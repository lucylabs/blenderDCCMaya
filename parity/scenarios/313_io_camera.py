"""File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0)."""
PARITY = {'import': ['fbx', 'abc'], 'reexport': ['fbx']}

import maya.cmds as cmds

cam = cmds.camera(focalLength=50, nearClipPlane=0.5, farClipPlane=5000)[0]
cmds.move(5, 4, 10, cam)
cmds.rotate(-20, 30, 0, cam)
cmds.select(clear=True)
