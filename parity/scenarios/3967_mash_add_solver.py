"""MASH: MASH > Dynamics > Add Solver (a Dynamics node and a Bullet solver)."""
PARITY = {'dump': ['mash'], 'menu': 'MASH/Dynamics/Add Solver', 'todo': 'MASH Dynamics / Bullet solver'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Dynamics")
out_solver = net.getSolver()
out_nodes = sorted(cmds.ls(type=("MASH_Dynamics", "MASH_BulletSolver")))
