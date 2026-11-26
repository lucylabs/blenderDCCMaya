"""nParticles > Emit from Object (EmitFromObject, defaults) on a selected sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nParticles/Emit from Object']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball")[0]
cmds.select(s)
mel.eval("EmitFromObject")
out_e = cmds.ls(type="pointEmitter")
out_par = cmds.listRelatives(out_e[0], parent=True)
