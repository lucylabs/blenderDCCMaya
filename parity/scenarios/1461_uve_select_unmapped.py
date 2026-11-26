"""UV Editor > Select > Unmapped Faces (SelectUnmappedFaces) after deleting two faces' UVs."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Select/Unmapped Faces']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.polyMapDel(c + ".f[2:3]")
cmds.select(c)
mel.eval("SelectUnmappedFaces")
out_sel = cmds.ls(sl=True, flatten=True)
