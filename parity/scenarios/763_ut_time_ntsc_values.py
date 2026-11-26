"""After currentUnit -time ntsc the curve is the same in seconds: getAttr -time 15 / 30 / 45 = film 12 / 24 / 36."""
PARITY = {"issues": [308], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 5), (48, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
out_film = [cmds.getAttr(c + ".translateX", time=t) for t in (12, 24, 36)]
cmds.currentUnit(time="ntsc")
out_ntsc = [cmds.getAttr(c + ".translateX", time=t) for t in (15, 30, 45)]
