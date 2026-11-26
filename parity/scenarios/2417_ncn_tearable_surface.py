"""nConstraint > Tearable Surface (nConstraintTearableSurface) on a cloth plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nConstraint/Tearable Surface'],
          'limit': 'Blender cloth has no tearing: Maya builds the tear set-up by splitting every vertex of the input '
                   '(polySplitVert1) and welding the output back (polyMergeVert1, polySoftEdge1), which leaves the same '
                   '40 edges renumbered (37 move) by its merge order; the kit makes the dynamicConstraint (weld, '
                   'connectionMethod 1) only, so those three history nodes and the edge order differ'}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.select(pl)
mel.eval("nConstraintTearableSurface")
out_dc = cmds.ls(type="dynamicConstraint")
out_m = [cmds.getAttr(n + ".constraintMethod") for n in out_dc]
out_cr = [cmds.getAttr(n + ".connectionMethod") for n in out_dc]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
