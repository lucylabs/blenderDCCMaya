"""Maya ASCII: every polygon primitive with non-default creation flags, moved (creation nodes in the .ma)"""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cmds.polySphere(r=2, sx=10, sy=6, n="sph")
cmds.polyCylinder(r=1, h=3, sx=8, sy=2, n="cyl"); cmds.move(4, 0, 0, "cyl")
cmds.polyCone(r=1, h=2, sx=6, n="cone"); cmds.move(-4, 0, 0, "cone")
cmds.polyPlane(w=3, h=2, sx=3, sy=2, n="pln"); cmds.move(0, 0, 4, "pln")
cmds.polyTorus(r=2, sr=0.3, sa=12, sh=6, n="tor"); cmds.move(0, 0, -5, "tor")
cmds.polyCube(w=1, h=2, d=3, sx=2, sy=2, sz=2, n="box"); cmds.rotate(0, 30, 0, "box")
cmds.select(clear=True)
