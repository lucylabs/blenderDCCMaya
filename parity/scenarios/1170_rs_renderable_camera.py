"""Render Settings: renderable camera switched from persp to a new camera."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Render/Render Settings...']}

import maya.cmds as cmds

cam = cmds.camera(n="shotCam")[0]
shape = cmds.listRelatives(cam, shapes=True)[0]
cmds.setAttr(shape + ".renderable", 1)
cmds.setAttr("perspShape.renderable", 0)
out_r = [cmds.getAttr(shape + ".renderable"), cmds.getAttr("perspShape.renderable")]
