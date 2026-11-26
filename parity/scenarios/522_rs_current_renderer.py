"""Render Settings: current renderer (defaultRenderGlobals.currentRenderer) and the image file prefix of a new scene.
mayapy without the Arnold plug-in reports mayaSoftware (the GUI default with Arnold loaded is arnold)."""
PARITY = {"issues": [101, 123], "tol": {}, "accepted": "currentRenderer not compared: headless mayapy has no Arnold and reports mayaSoftware; GUI Maya 2027 defaults to arnold, which the kit maps Cycles to (decision 2026-11-24)"}

import maya.cmds as cmds

renderer_note = cmds.getAttr("defaultRenderGlobals.currentRenderer")   # not compared (see PARITY accepted)
out_prefix = cmds.getAttr("defaultRenderGlobals.imageFilePrefix")
