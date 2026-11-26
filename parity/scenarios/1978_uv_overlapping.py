"""UV Editor > Select > Overlapping (SelectUVOverlappingComponents) on all UVs of an auto-projected sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Select/Overlapping']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.polyAutoProjection(a)
cmds.select(a + ".map[*]")
mel.eval("SelectUVOverlappingComponents")
out_sel = len(cmds.ls(sl=True, flatten=True))
