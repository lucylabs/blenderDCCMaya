"""UV Editor > UV Sets > Per Instance Sharing > Select Shared Instances (SelectSharedUVInstances)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/UV Sets/Per Instance Sharing/Select Shared Instances']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
i = cmds.instance(b, n="boxInst")[0]
cmds.move(2, 0, 0, i)
cmds.select(b)
mel.eval("SelectSharedUVInstances")
out_sel = cmds.ls(sl=True)
