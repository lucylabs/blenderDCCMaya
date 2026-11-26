"""Edit > Parent of three cubes under a scaled one (parent a b c p)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Parent']}

import maya.cmds as cmds

cs = [cmds.polyCube(n="c%d" % i)[0] for i in range(3)]
for i, c in enumerate(cs):
    cmds.move(i * 2, 0, 0, c)
p = cmds.polyCube(n="p")[0]
cmds.xform(p, t=(0, 3, 0), s=(2, 2, 2))
cmds.parent(cs, p)
out_kids = cmds.listRelatives(p, children=True, type="transform")
out_t = [cmds.getAttr(c + ".translate")[0] for c in cs]
