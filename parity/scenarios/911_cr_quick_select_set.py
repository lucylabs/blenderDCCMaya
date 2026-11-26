"""Create > Sets > Quick Select Set (sets -text gCharacterSet) of a cube and a sphere."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['layers'], 'menu': ['Create/Sets/Quick Select Set...']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]
cmds.select(a, b)
out_set = cmds.sets(text="gCharacterSet", n="quick")
out_members = sorted(cmds.sets(out_set, q=True))
out_text = cmds.sets(out_set, q=True, text=True)
