"""Edit > Delete by Type > Assets (DeleteSelectedContainers) of one selected asset."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete by Type/Assets']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.polyCone(n="cone")
ct = cmds.container(n="asset1", addNode=[a])
cmds.container(n="asset2", addNode=[c])
cmds.select("asset2")
mel.eval("DeleteSelectedContainers")
out_ct = cmds.ls(type="container")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
