"""Fields/Solvers > Use Selected as Source of Field (AttachSelectedAsSourceField): a sphere, then a field."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Use Selected as Source'], 'accepted': "out_p not compared: a GUI-Maya timing artefact. In the GUI recording, listRelatives -parent right after the menu item answered None, yet the same scene's dump (taken when the script ended) has the field under ball at its centre: the menu item parents the field after the script's next line has run (deferred). The final parent, the transforms and the selection are still compared", 'accepted_skip': {'outputs': ['out_p']}}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball")[0]
f = cmds.radial(n="rad")[0]
cmds.select(s, f)
mel.eval("AttachSelectedAsSourceField")
out_p = cmds.listRelatives(f, parent=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
