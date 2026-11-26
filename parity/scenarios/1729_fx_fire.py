"""Effects > Fire (Fire, defaults) on a selected sphere: emitter, particles and fields."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Effects/Fire']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball")[0]
cmds.select(s)
mel.eval("Fire")
out_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(dag=True) if cmds.nodeType(n) in ("particle", "nParticle", "pointEmitter", "gravityField", "turbulenceField", "dragField")))
