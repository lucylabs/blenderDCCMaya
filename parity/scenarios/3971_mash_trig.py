"""MASH: Trig node (defaults: amplitude 5, frequencies 0.1 / 0.2 / 0.3) over frames 1, 5, 12."""
PARITY = {'dump': ['mash@1,5,12'],
 'unverified': "MASH.api addNode of this node type fails in headless mayapy (the waiter's Attribute Editor "
               'template refresh raises; the node is not made): GUI Maya 2027.3 too (gui_record.py from the persistent session, 2026-11-26: same AEMASH_WaiterTemplate error, also with the waiter shown in the Attribute Editor; golden_gui/ kept): needs the MASH Editor own Add Node path',
 'todo': 'Trig node'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.addNode("MASH_Trig")
