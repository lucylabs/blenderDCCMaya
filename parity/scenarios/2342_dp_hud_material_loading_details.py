"""Display > Heads Up Display > Material Loading Details (ToggleMaterialLoadingDetailsVisibility), twice: the HUD option variables that change."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Heads Up Display/Material Loading Details']}

import maya.cmds as cmds
import maya.mel as mel

V = ['animationDetailsVisibility', 'capsLockVisibility', 'evaluationVisibility', 'hikDetailsVisibility', 'materialLoadingDetailsVisibility', 'particleCountVisibility', 'symmetryVisibility', 'viewportRendererVisibility', 'cacheVisibility', 'currentContainerVisibility', 'xgenHUDVisibility']
b0 = {k: cmds.optionVar(q=k) for k in V}
mel.eval("ToggleMaterialLoadingDetailsVisibility")
b1 = {k: cmds.optionVar(q=k) for k in V}
mel.eval("ToggleMaterialLoadingDetailsVisibility")
b2 = {k: cmds.optionVar(q=k) for k in V}
out_on = sorted(k for k in V if b1[k] != b0[k])
out_back = sorted(k for k in V if b2[k] != b0[k])
