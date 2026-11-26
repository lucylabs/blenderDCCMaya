"""Fields/Solvers > Initial State > Set Initial State (SetInitialState) of a fluid container at frame 3."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Initial State/Set Initial State']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("Create3DContainer")
fs = cmds.ls(type="fluidShape")[0]
ft = cmds.listRelatives(fs, parent=True)[0]
cmds.select(ft)
mel.eval("SetInitialState")
out_ic = cmds.listConnections(fs + ".inputData", source=True, destination=False) if cmds.attributeQuery("inputData", node=fs, exists=True) else None
out_ic2 = sorted(set(cmds.nodeType(n) for n in cmds.listConnections(fs, source=True, destination=False) or []))
