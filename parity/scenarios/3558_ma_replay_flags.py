"""Maya ASCII: polyExtrudeFacet -lsx / -lsy (local scale), move -ls on an object under a turned group, spaceLocator -p (local position) in the history replay"""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

c = cmds.polyCube(n="ext")[0]
cmds.polyExtrudeFacet(c + ".f[1]", ltz=1, lsx=0.5, lsy=0.7)
g = cmds.group(em=True, n="grp")
cmds.rotate(0, 45, 0, g)
k = cmds.polyCube(n="kid")[0]
cmds.parent(k, g)
cmds.rotate(0, 0, 30, k)
cmds.move(1, 0, 0, k, r=True, ls=True)
cmds.move(0, 2, 0, k, r=True, ls=True)
loc = cmds.spaceLocator(n="loc", p=(1, 2, 3))[0]
cmds.move(0, 0, 1, loc)
cmds.select(clear=True)
