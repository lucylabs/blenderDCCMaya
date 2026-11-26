"""Display > Per Camera Visibility > Remove From Exclusive (perCameraVisibility -exclusive -remove)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Per Camera Visibility/Remove From Exclusive']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cam = cmds.camera(n="cam")[0]
cam2 = cmds.camera(n="cam2")[0]
cmds.perCameraVisibility(b, c, camera=cam, exclusive=True)
cmds.perCameraVisibility(b, camera=cam, exclusive=True, remove=True)
out_ex = sorted(mel.eval("perCameraVisibility -c %s -q -ex" % cam) or [])
out_hi = sorted(mel.eval("perCameraVisibility -c %s -q -hi" % cam) or [])
out_hi2 = sorted(mel.eval("perCameraVisibility -c %s -q -hi" % cam2) or [])
