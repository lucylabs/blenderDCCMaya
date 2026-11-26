"""Maya ASCII: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0) (scene of 313_io_camera)"""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cam = cmds.camera(focalLength=50, nearClipPlane=0.5, farClipPlane=5000)[0]
cmds.move(5, 4, 10, cam)
cmds.rotate(-20, 30, 0, cam)
cmds.select(clear=True)
