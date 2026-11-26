"""nCache > Memory Caching > Disable (DisableMemoryCaching) of a selected particle object."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCache/Memory Caching/Disable']}

import maya.cmds as cmds
import maya.mel as mel

pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
ps = cmds.listRelatives(pt, shapes=True)[0]
cmds.select(pt)
mel.eval("EnableMemoryCaching")
cmds.select(pt)
mel.eval("DisableMemoryCaching")
out_cd = cmds.getAttr(ps + ".cacheData")
