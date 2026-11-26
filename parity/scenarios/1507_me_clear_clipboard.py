"""Mesh > Clipboard Actions > Clear Clipboard (PolygonClearClipboard) between Copy and Paste Attributes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Clipboard Actions/Clear Clipboard']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="src")[0]
b = cmds.polyCube(n="dst")[0]
cmds.polyEditUV(a + ".map[*]", u=0.2)
cmds.select(a)
mel.eval("PolygonCopy")
mel.eval("PolygonClearClipboard")
cmds.select(b)
try:
    mel.eval("PolygonPaste")
    out_paste = "ok"
except Exception:
    out_paste = "error"
