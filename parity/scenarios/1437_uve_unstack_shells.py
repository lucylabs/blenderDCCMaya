"""UV Editor > Modify > Unstack Shells (UVUnstackShells) on two combined planes whose UV shells overlap."""
PARITY = {'unverified': "no valid Maya recording: the runtime command changes nothing from a script (GUI and headless), and triggering the UV Editor's real Modify menu action (Qt QAction, parity/ui/gui_drive_record.py, 2026-11-26) changes nothing either; needs an artist's click with the UV Editor focused", 'tol': {}, 'skip': ['meshes', 'history', 'outputs'], 'accepted': 'UVUnstackShells runs performUnstackShells, which changes nothing when called from a script (GUI and headless Maya, UV Editor open); the kit runs the menu behaviour. Needs a recording driven through the UV Editor UI.', 'menu': ['UV Editor/Modify/Unstack Shells']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyPlane(n="p1", sx=1, sy=1)[0]
b = cmds.polyPlane(n="p2", sx=1, sy=1)[0]
cmds.move(2, 0, 0, b)
c = cmds.polyUnite(a, b, n="box", ch=False)[0]
cmds.select(c + ".f[*]")
mel.eval("UVUnstackShells")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
