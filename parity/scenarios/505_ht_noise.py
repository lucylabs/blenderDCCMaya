"""Hypershade: noise texture default attributes."""
PARITY = {"issues": [25, 122], "tol": {}}

import maya.cmds as cmds

n = cmds.shadingNode("noise", asTexture=True)
out_name = n
out_defaults = {a: cmds.getAttr(n + "." + a) for a in ("threshold", "amplitude", "ratio", "frequencyRatio", "depthMax",
                                                      "inflection", "time", "frequency", "noiseType", "density")}
