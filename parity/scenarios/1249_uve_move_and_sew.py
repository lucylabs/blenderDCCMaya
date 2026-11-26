"""UV Editor > Cut/Sew > Move and Sew (polyMapSewMove) after cutting a cube face out."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Cut/Sew/Move and Sew']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyMapCut(c + ".e[0]")
out_node = cmds.polyMapSewMove(c + ".e[0]")
out_shells = cmds.polyEvaluate(c, uvShell=True)
