"""Render Settings > Image format PNG (defaultRenderGlobals.imageFormat 32) and frame padding 4."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Render Settings/Common/Image Format']}

import maya.cmds as cmds

cmds.polyCube(n="box")
cmds.setAttr("defaultRenderGlobals.imageFormat", 32)
cmds.setAttr("defaultRenderGlobals.extensionPadding", 4)
out_r = [cmds.getAttr("defaultRenderGlobals." + k) for k in ("imageFormat", "extensionPadding")]
