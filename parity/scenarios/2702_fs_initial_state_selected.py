"""Fields/Solvers > Initial State > Set for Selected (setDynStartState) after moving a particle at frame 5."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Initial State/Set for Selected']}

import maya.cmds as cmds
import maya.mel as mel

pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
cmds.currentTime(5)
cmds.particle(pt, e=True, order=1, attribute="position", vectorValue=(2, 3, 4))
cmds.select(pt)
mel.eval("setDynStartState")
cmds.currentTime(1)
out_p1 = [round(v, 4) for v in cmds.particle(pt, q=True, order=1, attribute="position")]
