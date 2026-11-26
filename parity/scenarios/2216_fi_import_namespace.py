"""File > Import (file -import -namespace imp) of an exported cube next to a cube of the same name."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['File/Import...']}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b14")
os.makedirs(D, exist_ok=True)
b = cmds.polyCube(n="box")[0]
cmds.move(2, 0, 0, b)
p = cmds.file(os.path.join(D, "x_ns.ma"), exportAll=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.polyCube(n="box")
cmds.file(p, i=True, namespace="imp")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_tx = cmds.getAttr("imp:box.translateX")
