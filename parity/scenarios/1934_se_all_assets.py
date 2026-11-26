"""Select > All by Type > Assets (SelectAllAssets) after an asset container holding a sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Assets']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polySphere(n="ball")[0]
cmds.container(n="asset1", addNode=[b])
cmds.select(clear=True)
mel.eval("SelectAllAssets")
out_sel = sorted(cmds.ls(sl=True))
