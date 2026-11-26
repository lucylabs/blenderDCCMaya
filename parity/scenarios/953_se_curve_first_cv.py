"""Select > First CV (SelectCurveCVsFirst) on a 5-CV curve."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/First CV']}

import maya.cmds as cmds
import maya.mel as mel

crv = cmds.curve(n="crv", d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 1), (4, 0, 0), (6, 1, 0)])
cmds.select(crv)
mel.eval("SelectCurveCVsFirst")
out_sel = cmds.ls(sl=True, flatten=True)
