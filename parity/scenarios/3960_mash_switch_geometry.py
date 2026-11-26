"""MASH: MASH > Utilities > Switch MASH Geometry Type (Repro -> Instancer) with the waiter selected."""
PARITY = {'dump': ['mash'],
 'menu': 'MASH/Utilities/Switch MASH Geometry Type',
 'unverified': 'SwitchMashGeometryType changes nothing in headless mayapy (waiter, Repro mesh, Repro node or '
               'Distribute selected), and in GUI Maya 2027.3 too when run from a script (gui_record.py, 2026-11-26: no dialog, nothing switched; the MASH > Utilities menu action triggered through Qt with the waiter selected switches nothing either; golden_gui/ kept): needs an interactive check by an artist'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
cmds.select("MASH1")
mel.eval("SwitchMashGeometryType")
out_nodes = sorted(cmds.ls(type=("MASH_Repro", "instancer")))
