"""UV Editor > Modify > Unstack Shells (UVUnstackShells) on two combined planes whose UV shells overlap."""
PARITY = {'unverified': 'no valid Maya recording: the runtime command changes nothing when run from a script (GUI and headless); the meshes/history/outputs it would change are skipped, so this row is not counted as PASS', 'tol': {}, 'skip': ['meshes', 'history', 'outputs'], 'accepted': 'UVUnstackShells runs performUnstackShells, which changes nothing when called from a script (GUI and headless Maya, UV Editor open); the kit runs the menu behaviour. Needs a recording driven through the UV Editor UI.', 'menu': ['UV Editor/Modify/Unstack Shells']}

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
