"""Bifrost Graph: mesh_to_volume then volume_to_mesh of a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Bifrost Graph'], 'dump': ['xgen'], 'unverified': 'Bifrost is not installed in this Maya 2027.3 (no bifrostGraph / Boss plug-in); record once it is installed', 'todo': 'Bifrost graph evaluation (no Blender equivalent; Geometry Nodes stand-in not built)'}

import maya.cmds as cmds

cmds.loadPlugin("bifrostGraph")
cube = cmds.polyCube()[0]
shape = cmds.createNode("bifrostGraphShape")
cmds.vnnCompound(shape, "/", addNode="BifrostGraph,Modeling::Converters,mesh_to_volume")
cmds.vnnCompound(shape, "/", addNode="BifrostGraph,Modeling::Converters,volume_to_mesh")
out_nodes = cmds.vnnCompound(shape, "/", listNodes=True)
