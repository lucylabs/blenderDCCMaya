"""MASH: MASH > Dynamics > Add Shell Dynamics (createShellDynamics) on a cube."""
PARITY = {'dump': ['mash'],
 'menu': 'MASH/Dynamics/Add Shell Dynamics',
 'todo': "MASH Bullet dynamics (no Bullet solver in Blender's GN)"}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createShellDynamics(cube)
out_nodes = sorted(cmds.ls(type=("MASH_Dynamics", "MASH_BulletSolver", "MASH_Waiter")))
