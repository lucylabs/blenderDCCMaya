"""Render Settings defaults in a new scene: size, frame range, image format."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Render/Render Settings...']}

import maya.cmds as cmds

out_wh = [cmds.getAttr("defaultResolution.width"), cmds.getAttr("defaultResolution.height")]
out_range = [cmds.getAttr("defaultRenderGlobals.startFrame"), cmds.getAttr("defaultRenderGlobals.endFrame")]
out_anim = cmds.getAttr("defaultRenderGlobals.animation")
out_fmt = cmds.getAttr("defaultRenderGlobals.imageFormat")
