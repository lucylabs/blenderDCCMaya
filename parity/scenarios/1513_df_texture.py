"""Deform > Texture (CreateTextureDeformer, default options) on a plane: a texture deformer with no texture."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Texture']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="sheet", sx=2, sy=2)[0]
cmds.select(c)
mel.eval("CreateTextureDeformer")
out_def = cmds.ls(type="textureDeformer")
