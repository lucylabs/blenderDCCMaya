"""camera -fl 50 -hfa 1.417 -vfa 0.945 -ncp 1 -fcp 1000 (35 mm full aperture style)."""
PARITY = {"issues": [468], "tol": {}}

import maya.cmds as cmds

out_cam = cmds.camera(focalLength=50, horizontalFilmAperture=1.417, verticalFilmAperture=0.945, nearClipPlane=1,
                      farClipPlane=1000)
out_fl = cmds.camera(out_cam[1], q=True, focalLength=True)
