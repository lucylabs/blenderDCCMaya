"""Visualize > Ghost Selected (ghosting -action ghost) of a selected keyed cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Visualize/Ghost Selected']}

import maya.cmds as cmds

import os
import sys
if os.path.basename(sys.executable).startswith("mayapy"):
    raise RuntimeError("ghosting hangs in headless mayapy: GUI recording only")
b = cmds.polyCube(n="box")[0]
cmds.setKeyframe(b, attribute="tx", t=1, v=0)
cmds.setKeyframe(b, attribute="tx", t=10, v=5)
s = cmds.polySphere(n="ball")[0]
cmds.setKeyframe(s, attribute="ty", t=1, v=0)
cmds.setKeyframe(s, attribute="ty", t=10, v=5)
cmds.select(b)
cmds.ghosting(b, action="ghost")
out_g = [cmds.getAttr(n + ".ghosting") for n in (b, s)]
try:
    out_go = sorted(cmds.ghosting(q=True, allGhostedObjects=True) or [])
except RuntimeError as e:
    out_go = str(e)
