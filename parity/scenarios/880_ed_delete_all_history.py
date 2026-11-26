"""Edit > Delete All by Type > History (delete -all -ch) with two meshes with history."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Delete All by Type/History']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
cmds.polySmooth(a)
b = cmds.polySphere(n="ballB")[0]
cmds.move(3, 0, 0, b)
cmds.polyTriangulate(b)
cmds.delete(all=True, constructionHistory=True)
out_hist = sorted(n for n in cmds.ls(type="polyBase"))
