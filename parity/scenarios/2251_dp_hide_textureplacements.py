"""Display > Hide > Texture Placements (HideTexturePlacements): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Hide/Texture Placements']}

import maya.cmds as cmds
import maya.mel as mel

n = cmds.shadingNode("place3dTexture", asUtility=True, n="p3d")
tr = [n]
mel.eval("HideTexturePlacements")
out_v = [cmds.getAttr(t + ".visibility") for t in tr]
