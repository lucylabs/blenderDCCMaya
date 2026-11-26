"""Select > All by Type > Lattices (SelectAllLattices)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Lattices']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.lattice(c, divisions=(2, 2, 2), objectCentered=True, n="lat")
cmds.select(clear=True)
mel.eval("SelectAllLattices")
out_sel = sorted(n for n in cmds.ls(sl=True) if n not in ("persp", "top", "front", "side"))
