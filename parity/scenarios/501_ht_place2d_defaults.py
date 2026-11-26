"""Hypershade: place2dTexture (shadingNode -asUtility) default attribute values."""
PARITY = {"issues": [25, 122], "tol": {}}

import maya.cmds as cmds

p = cmds.shadingNode("place2dTexture", asUtility=True)
out_name = p
out_defaults = {a: cmds.getAttr(p + "." + a) for a in ("coverage", "translateFrame", "rotateFrame", "mirrorU",
                                                      "mirrorV", "wrapU", "wrapV", "stagger", "repeatUV", "offset",
                                                      "rotateUV", "noiseUV")}
