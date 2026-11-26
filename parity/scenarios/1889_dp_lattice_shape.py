"""Display > Animation > Lattice Shape (ToggleLatticeShape: toggle) on a selected lattice."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Animation/Lattice Shape']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
ffd, lat, base = cmds.lattice(b, n="ffd")
ls = cmds.listRelatives(lat, shapes=True)[0]
cmds.select(lat)
mel.eval("ToggleLatticeShape")
out_d = cmds.getAttr(ls + ".dispLattice")
