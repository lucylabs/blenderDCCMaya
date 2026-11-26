"""Edit > Delete All by Type > Strokes (DeleteAllStrokes) in a scene without strokes: nothing goes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Strokes']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
mel.eval("DeleteAllStrokes")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
