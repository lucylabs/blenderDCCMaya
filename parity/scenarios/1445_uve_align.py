"""UV Editor > Modify > Align (AlignUV, default options: U min) on a plane's top row."""
PARITY = {'unverified': "no valid Maya recording: the runtime command changes nothing from a script (GUI and headless), and triggering the UV Editor's real Modify menu action (Qt QAction, parity/ui/gui_drive_record.py, 2026-11-26) changes nothing either; needs an artist's click with the UV Editor focused", 'tol': {}, 'skip': ['meshes', 'history', 'outputs'], 'accepted': 'AlignUV runs performTextureViewAlignUVsOptions, which changes nothing when called from a script (GUI and headless Maya, UV Editor open); the kit runs the menu behaviour. Needs a recording driven through the UV Editor UI.', 'menu': ['UV Editor/Modify/Align']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=4, sy=1)[0]
cmds.polyEditUV(c + ".map[6]", v=0.05)
cmds.polyEditUV(c + ".map[8]", u=-0.04)
cmds.select(c + ".map[5:9]")
mel.eval("AlignUV")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
