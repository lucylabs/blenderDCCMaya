"""Workflow: facial blend shape setup. Sphere head, three targets (smile, blink, jawOpen) with vertex moves, blendShape,
weights keyed over 20 frames, sampled."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["blendshape"]}

import maya.cmds as cmds

head = cmds.polySphere(r=1, sx=8, sy=8, n="head")[0]
targets = []
for name, comps, d in (("smile", "vtx[17:19]", (0, 0.2, 0.1)), ("blink", "vtx[44:46]", (0, -0.15, 0)),
                       ("jawOpen", "vtx[8:15]", (0, -0.4, 0.1))):
    t = cmds.duplicate(head, n=name)[0]
    cmds.move(d[0], d[1], d[2], t + "." + comps, r=True)
    cmds.move(3 * (len(targets) + 1), 0, 0, t)
    targets.append(t)
bs = cmds.blendShape(targets, head, n="face_bs")[0]
cmds.setKeyframe(bs + ".smile", t=1, v=0)
cmds.setKeyframe(bs + ".smile", t=10, v=1)
cmds.setKeyframe(bs + ".blink", t=5, v=0)
cmds.setKeyframe(bs + ".blink", t=8, v=1)
cmds.setKeyframe(bs + ".blink", t=11, v=0)
cmds.setKeyframe(bs + ".jawOpen", t=1, v=0)
cmds.setKeyframe(bs + ".jawOpen", t=20, v=0.7)
out_samples = {}
for f in (1, 8, 10, 15):
    cmds.currentTime(f)
    out_samples[str(f)] = cmds.blendShape(bs, q=True, weight=True)
cmds.currentTime(8)
out_targets = cmds.blendShape(bs, q=True, target=True)
