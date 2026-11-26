"""Modify > Asset > Advanced Assets > Set Current Asset > None (container -edit -current 0)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Advanced Assets/Set Current Asset/None']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.polyCone(n="cone")
ct = cmds.container(n="asset1", addNode=[a])
cmds.container(ct, edit=True, current=True)
out_before = cmds.container(q=True, current=True)
mel.eval("ClearCurrentContainer")
out_after = cmds.container(q=True, current=True)
