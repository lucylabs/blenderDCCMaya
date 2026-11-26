"""Modify > Asset > Publish Node (PublishNode) of the selected box in an asset: the name prompt answered with its default."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Publish Node'], 'gui': 'GUI-only golden: Maya prompts for the published name (Publish Node dialog, default OK with its default text); recorded through the real dialog (parity/ui/gui_drive_record.py, 2026-11-26)'}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
ct = cmds.container(n="asset1", addNode=[a, c])
cmds.select(a)
mel.eval("PublishNode")
out_pn = cmds.containerPublish(ct, q=True, publishNode=True)
out_bn = cmds.containerPublish(ct, q=True, bindNode=True)
