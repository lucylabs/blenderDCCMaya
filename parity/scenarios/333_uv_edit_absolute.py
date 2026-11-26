"""polyEditUV -r 0 -u 0.9 -v 0.1 (absolute) on one UV of a plane; query its value back."""
PARITY = {}

import maya.cmds as cmds

pl = cmds.polyPlane(sx=1, sy=1)[0]
cmds.polyEditUV(pl + ".map[0]", relative=False, u=0.9, v=0.1)
out_uv = cmds.polyEditUV(pl + ".map[0]", query=True)
