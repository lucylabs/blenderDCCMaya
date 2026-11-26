"""Render Settings: setAttr defaultResolution width 1920 / height 1080 (setAttr only: deviceAspectRatio is not
recomputed); camera filmFit unaffected."""
PARITY = {"issues": [101, 345, 533], "tol": {"out": 1e-5}}

import maya.cmds as cmds

cmds.setAttr("defaultResolution.width", 1920)
cmds.setAttr("defaultResolution.height", 1080)
out_res = [cmds.getAttr("defaultResolution.width"), cmds.getAttr("defaultResolution.height"),
           cmds.getAttr("defaultResolution.deviceAspectRatio")]
cmds.setAttr("defaultResolution.deviceAspectRatio", 1920.0 / 1080.0)
out_dar = cmds.getAttr("defaultResolution.deviceAspectRatio")
