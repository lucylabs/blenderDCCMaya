"""Create > Sweep Mesh (CreateSweepMesh, default options) on a NURBS circle."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Sweep Mesh']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("sweep", quiet=True)   # loaded in a default Maya GUI session
crv = cmds.circle(n="path", nr=(0, 1, 0), r=3)[0]
cmds.select(crv)
mel.eval("CreateSweepMesh")
out_meshes = cmds.ls(type="mesh")
