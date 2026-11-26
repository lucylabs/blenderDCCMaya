"""Render Settings: animation on, frames 5-50 by 2 (defaultRenderGlobals)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Render/Render Settings...']}

import maya.cmds as cmds

cmds.setAttr("defaultRenderGlobals.animation", 1)
cmds.setAttr("defaultRenderGlobals.startFrame", 5)
cmds.setAttr("defaultRenderGlobals.endFrame", 50)
cmds.setAttr("defaultRenderGlobals.byFrameStep", 2)
out_range = [cmds.getAttr("defaultRenderGlobals.animation"), cmds.getAttr("defaultRenderGlobals.startFrame"),
             cmds.getAttr("defaultRenderGlobals.endFrame"), cmds.getAttr("defaultRenderGlobals.byFrameStep")]
