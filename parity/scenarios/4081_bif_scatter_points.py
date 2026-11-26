"""Bifrost Graph: scatter_points on a mesh with a fixed seed (point count)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Bifrost Graph'], 'dump': ['xgen'], 'unverified': 'Bifrost is not installed in this Maya 2027.3 (no bifrostGraph / Boss plug-in); record once it is installed', 'todo': 'Bifrost graph evaluation (no Blender equivalent; Geometry Nodes stand-in not built)'}

import maya.cmds as cmds

cmds.loadPlugin("bifrostGraph")
plane = cmds.polyPlane(w=10, h=10)[0]
shape = cmds.createNode("bifrostGraphShape")
cmds.vnnCompound(shape, "/", addNode="BifrostGraph,Core::Sampling,scatter_points")
out_nodes = cmds.vnnCompound(shape, "/", listNodes=True)
