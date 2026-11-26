"""aiAreaLight / aiSkyDomeLight / aiPhotometricLight made with shadingNode -asLight (a script's way): names (transform1 ...), selection, defaultLightSet."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

out_made = []
for t in ("aiAreaLight", "aiSkyDomeLight", "aiPhotometricLight"):
    out_made.append([cmds.shadingNode(t, asLight=True), cmds.ls(sl=True)])
out_lightset = sorted(cmds.sets("defaultLightSet", q=True))
out_types = sorted(cmds.ls(type=["aiAreaLight", "aiSkyDomeLight", "aiPhotometricLight"]))
out_parents = [cmds.listRelatives(s, parent=True) for s in out_types]
