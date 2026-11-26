"""Graph Editor > Keys > Remove Key > Redundant Keys (pythonRunTimeCommand animcurve_tools.cmd.grapheditor.removeredundantkeys 0): picked keys whose value equals both neighbours' are removed."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Keys/Remove Key/Redundant Keys']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 4), (10, 4), (15, 4), (20, 9), (25, 2), (30, 2), (35, 2)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
for t, v in ((1, 1), (10, 1), (20, 1), (30, 5)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.select(c)
cmds.selectKey(clear=True)
cmds.selectKey(c, attribute="translateX", t=(1, 35), add=True)
cmds.selectKey(c, attribute="translateY", t=(1, 30), add=True)
mel.eval('pythonRunTimeCommand animcurve_tools.cmd.grapheditor.removeredundantkeys 0')
out_keys = [(a, cmds.keyframe(c, attribute=a, q=True, timeChange=True), [round(v, 4) for v in cmds.keyframe(c, attribute=a, q=True, valueChange=True)]) for a in ("translateX", "translateY")]
out_ksel = [(a, [round(t, 4) for t in cmds.keyframe(c, attribute=a, q=True, selected=True, timeChange=True) or []]) for a in ("translateX", "translateY")]
