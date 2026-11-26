"""Render Settings defaults on a new scene: defaultRenderGlobals startFrame / endFrame / byFrameStep / animation /
imageFormat / extensionPadding / outFormatControl / putFrameBeforeExt / periodInExt."""
PARITY = {"issues": [101, 123], "tol": {}}

import maya.cmds as cmds

out_globals = {a: cmds.getAttr("defaultRenderGlobals." + a) for a in (
    "startFrame", "endFrame", "byFrameStep", "animation", "imageFormat", "extensionPadding", "outFormatControl",
    "putFrameBeforeExt", "periodInExt")}
