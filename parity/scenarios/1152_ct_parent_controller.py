"""Control > Parent Controller (controller -p): child control tagged under its parent."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Control/Parent Controller']}

import maya.cmds as cmds

a = cmds.circle(n="ctrlA")[0]
b = cmds.circle(n="ctrlB")[0]
cmds.controller(a)
cmds.controller(b)
cmds.controller(b, a, p=True)
out_parent = cmds.controller(b, q=True, parent=True)
out_children = cmds.controller(a, q=True, children=True)
