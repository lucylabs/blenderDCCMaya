"""Create > Free Image Plane (imagePlane, default options)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Create/Free Image Plane']}

import maya.cmds as cmds

out_ip = cmds.imagePlane()
out_w = cmds.getAttr(out_ip[1] + ".width")
out_h = cmds.getAttr(out_ip[1] + ".height")
