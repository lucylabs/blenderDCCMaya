"""nConstraint > Tearable Surface (nConstraintTearableSurface) of a selected nCloth plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nConstraint/Tearable Surface'], 'limit': "Blender's cloth can't tear: Maya splits every vertex for the tear (polySplitVert before the nCloth, polyMergeVert / polySoftEdge after it, renumbering the output's edges); the kit keeps the mesh whole"}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("nClothCreate")
cmds.select(pl)
mel.eval('nConstraintTearableSurface')
dc = cmds.ls(type="dynamicConstraint")[0]
out_dc = cmds.ls(type="dynamicConstraint")
out_nc = len(cmds.ls(type="nComponent"))
out_a = [cmds.getAttr(dc + "." + a) for a in ("constraintMethod", "connectionMethod", "glueStrength", "strength", "tangentStrength", "componentRelation", "connectWithinComponent")]
out_sel = cmds.ls(sl=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
