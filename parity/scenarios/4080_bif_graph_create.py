"""Create > Bifrost Graph: an empty bifrostGraphShape under bifrostGraph1."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Bifrost Graph'], 'dump': ['xgen'], 'unverified': 'Bifrost is not installed in this Maya 2027.3 (no bifrostGraph / Boss plug-in); record once it is installed', 'todo': 'Bifrost graph evaluation (no Blender equivalent; Geometry Nodes stand-in not built)'}

import maya.cmds as cmds

cmds.loadPlugin("bifrostGraph")
shape = cmds.createNode("bifrostGraphShape")
out_shape = shape
out_parent = cmds.listRelatives(shape, parent=True)
