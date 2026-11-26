"""Display > Per Camera Visibility > Remove All For Camera (perCameraVisibility -removeCamera)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Per Camera Visibility/Remove All For Camera']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cam = cmds.camera(n="cam")[0]
cam2 = cmds.camera(n="cam2")[0]
cmds.perCameraVisibility(b, camera=cam, hide=True)
cmds.perCameraVisibility(c, camera=cam2, hide=True)
cmds.perCameraVisibility(camera=cam, removeCamera=True)
out_ex = sorted(mel.eval("perCameraVisibility -c %s -q -ex" % cam) or [])
out_hi = sorted(mel.eval("perCameraVisibility -c %s -q -hi" % cam) or [])
out_hi2 = sorted(mel.eval("perCameraVisibility -c %s -q -hi" % cam2) or [])
