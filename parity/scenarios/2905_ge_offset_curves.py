"""Graph Editor > Curves > Offset Curves (pythonRunTimeCommandWithArgs animcurve_tools.cmd.offsetcurves 0 "commandMode=animcurve_utilities.eCommandMode.kGraphEditor") of tx keys 5-15 and the ty key at 20."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Offset Curves']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 4), (10, 4), (15, 4), (20, 9), (25, 2), (30, 2), (35, 2)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
for t, v in ((1, 1), (10, 1), (20, 1), (30, 5)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.select(c)
cmds.selectKey(clear=True)
cmds.selectKey(c, attribute="translateX", t=(5, 15), add=True)
cmds.selectKey(c, attribute="translateY", t=(20, 20), add=True)
try:
    mel.eval('pythonRunTimeCommandWithArgs animcurve_tools.cmd.offsetcurves 0 "commandMode=animcurve_utilities.eCommandMode.kGraphEditor"')
    out_err = False
except RuntimeError:
    out_err = True
out_keys = [(a, cmds.keyframe(c, attribute=a, q=True, timeChange=True), [round(v, 4) for v in cmds.keyframe(c, attribute=a, q=True, valueChange=True)]) for a in ("translateX", "translateY")]
out_ksel = [(a, [round(t, 4) for t in cmds.keyframe(c, attribute=a, q=True, selected=True, timeChange=True) or []]) for a in ("translateX", "translateY")]
