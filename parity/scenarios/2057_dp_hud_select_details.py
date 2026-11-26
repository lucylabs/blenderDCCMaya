"""Display > Heads Up Display > Select Details (ToggleSelectDetails), twice: the HUD option variables that change."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Heads Up Display/Select Details']}

import maya.cmds as cmds
import maya.mel as mel

V = ['cameraNamesVisibility', 'currentFrameVisibility', 'focalLengthVisibility', 'frameRateVisibility', 'objectDetailsVisibility', 'polyCountVisibility', 'sceneTimecodeVisibility', 'selectDetailsVisibility', 'viewAxisVisibility', 'viewCubeShowCube', 'inViewMessageEnable', 'inViewEditorVisible']
b0 = {k: cmds.optionVar(q=k) for k in V}
mel.eval("ToggleSelectDetails")
b1 = {k: cmds.optionVar(q=k) for k in V}
mel.eval("ToggleSelectDetails")
b2 = {k: cmds.optionVar(q=k) for k in V}
out_on = sorted(k for k in V if b1[k] != b0[k])
out_back = sorted(k for k in V if b2[k] != b0[k])
