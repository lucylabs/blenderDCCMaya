"""Create > Construction Plane (CreateConstructionPlane, defaults)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Construction Plane']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
mel.eval("CreateConstructionPlane")
out_p = cmds.ls(type="plane")
out_sel = cmds.ls(sl=True)
out_r = cmds.getAttr(cmds.listRelatives(out_p[0], parent=True)[0] + ".rotate")
