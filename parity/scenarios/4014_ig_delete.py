"""Delete a description: its base / scale / sculpt nodes go, the hair shader stays."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Create Interactive Groom Splines'], 'dump': ['xgen']}

import maya.cmds as cmds

plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.04, length=2.0, cvCount=5, generatorSeed=1, createDefaultHair=True)
cmds.delete("groom")
out_bases = cmds.ls(type="xgmSplineBase")
out_mods = cmds.ls(type=["xgmModifierScale", "xgmModifierSculpt"])
out_list = cmds.xgmSplineQuery(listSplineDescriptions=True)
out_shaders = cmds.ls(type="hairPhysicalShader")
