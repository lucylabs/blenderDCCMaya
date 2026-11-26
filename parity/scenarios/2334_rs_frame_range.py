"""Render Settings > Frame Range (defaultRenderGlobals animation on, start 5, end 50, by frame 2)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Render Settings/Common/Frame Range']}

import maya.cmds as cmds

cmds.polyCube(n="box")
cmds.setAttr("defaultRenderGlobals.animation", 1)
cmds.setAttr("defaultRenderGlobals.startFrame", 5)
cmds.setAttr("defaultRenderGlobals.endFrame", 50)
cmds.setAttr("defaultRenderGlobals.byFrameStep", 2)
out_r = [cmds.getAttr("defaultRenderGlobals." + k) for k in ("animation", "startFrame", "endFrame", "byFrameStep")]
