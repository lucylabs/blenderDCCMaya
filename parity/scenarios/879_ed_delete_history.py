"""Edit > Delete by Type > History (delete -ch) on a bevelled cube: inputs gone, shape kept."""
PARITY = {'limit': "Maya keeps the 22 UVs polyBevel3 leaves unused (38 UV ids, 16 on faces); Blender stores UVs per face corner, it can't hold unused ones (every face's UVs match)", 'tol': {}, 'skip': [], 'menu': ['Edit/Delete by Type/History']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyBevel3(c + ".e[0]", fraction=0.3)
cmds.delete(c, constructionHistory=True)
out_hist = [n for n in cmds.listHistory(c) if cmds.nodeType(n).startswith("poly")]
