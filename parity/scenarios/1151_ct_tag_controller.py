"""Control > Tag As Controller (controller) on a curve control."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Control/Tag As Controller']}

import maya.cmds as cmds

c = cmds.circle(n="ctrl")[0]
cmds.controller(c)
out_is = cmds.controller(c, isController=True)
out_all = cmds.controller(allControllers=True)
