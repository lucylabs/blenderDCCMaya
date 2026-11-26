"""Fields/Solvers > Initial State > Clear Initial State (clearDynStartState) after Set for Selected."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Initial State/Clear Initial State']}

import maya.cmds as cmds
import maya.mel as mel

pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
cmds.currentTime(5)
cmds.particle(pt, e=True, order=1, attribute="position", vectorValue=(2, 3, 4))
cmds.select(pt)
mel.eval("setDynStartState")
cmds.select(pt)
mel.eval("clearDynStartState")
cmds.currentTime(1)
out_n = cmds.particle(pt, q=True, count=True)
