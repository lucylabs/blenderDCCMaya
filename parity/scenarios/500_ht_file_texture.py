"""Hypershade: Create > 2D Textures > File (shadingNode -asTexture -isColorManaged file); fileTextureName set; names,
colorSpace and other defaults."""
PARITY = {"issues": [25, 122], "tol": {}}

import maya.cmds as cmds

f = cmds.shadingNode("file", asTexture=True, isColorManaged=True)
cmds.setAttr(f + ".fileTextureName", "/tmp/parity_missing_texture.png", type="string")
out_name = f
out_type = cmds.nodeType(f)
out_path = cmds.getAttr(f + ".fileTextureName")
out_defaults = {a: cmds.getAttr(f + "." + a) for a in ("colorSpace", "alphaGain", "alphaOffset", "colorGain",
                                                      "colorOffset", "defaultColor", "filterType", "alphaIsLuminance",
                                                      "uvTilingMode", "ignoreColorSpaceFileRules")}
