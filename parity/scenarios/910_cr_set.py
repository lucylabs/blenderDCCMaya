"""Create > Sets > Set (sets on the selection) of two cubes."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['layers'], 'menu': ['Create/Sets/Set']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.select(a, b)
out_set = cmds.sets(n="mySet")
out_members = sorted(cmds.sets(out_set, q=True))
