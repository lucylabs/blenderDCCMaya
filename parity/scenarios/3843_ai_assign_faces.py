"""Two Arnold shaders (aiStandardSurface, aiLambert) assigned to faces of one cube, an aiFlat to a sphere; per-face materials."""
PARITY = {'dump': ['materials']}

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

cube = cmds.polyCube(n="box")[0]
ball = cmds.polySphere(n="ball", sx=8, sy=6)[0]
mats = []
for t, name, col in (("aiStandardSurface", "metal", (0.9, 0.9, 0.9)), ("aiLambert", "clay", (0.6, 0.3, 0.2)),
                     ("aiFlat", "flat", (0.1, 0.8, 0.1))):
    sh = cmds.shadingNode(t, asShader=True, n=name)
    cmds.setAttr(sh + (".baseColor" if t == "aiStandardSurface" else ".Kd_color" if t == "aiLambert" else ".color"),
                 *col)
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=name + "SG")
    cmds.connectAttr(sh + ".outColor", sg + ".surfaceShader")
    mats.append(sg)
cmds.sets(cube + ".f[0:2]", e=True, forceElement=mats[0])
cmds.sets(cube + ".f[3:5]", e=True, forceElement=mats[1])
cmds.sets(ball, e=True, forceElement=mats[2])
out_members = [sorted(cmds.sets(sg, q=True) or []) for sg in mats]
out_values = [cmds.getAttr("clay.Kd_color"), cmds.getAttr("flat.color")]
