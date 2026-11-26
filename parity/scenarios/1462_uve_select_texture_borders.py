"""UV Editor > Select > Texture Borders (SelectUVBorderComponents) on a cube with one face selected."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Select/Texture Borders']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.select(c + ".f[1]")
mel.eval("SelectUVBorderComponents")
out_sel = cmds.ls(sl=True, flatten=True)
