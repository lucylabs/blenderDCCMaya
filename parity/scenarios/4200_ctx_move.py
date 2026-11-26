"""Tool context: Move Tool settings through manipMoveContext on Maya's context "Move".

The context Modify/Transformation Tools/Move Tool starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then mode, snap, snapValue, preserveChildPosition, tweakMode, preserveUV set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"limit": "Blender has no Tweak Mode for the Move tool (tweakMode stays off: Blender's Tweak select tool drags without selecting first) and no own translate step: Step Snap moves by one grid unit (snapValue stays 1.0)", "tol": {}, "skip": [], "menu": ['Modify/Transformation Tools/Move Tool']}

import maya.cmds as cmds

CTX = 'Move'
FLAGS = ['mode', 'snap', 'snapValue', 'snapRelative', 'preserveChildPosition', 'preserveUV', 'tweakMode', 'xformConstraint', 'constrainAlongNormal', 'snapComponentsRelative', 'snapLiveFaceCenter', 'snapLivePoint', 'pinPivot', 'bakePivotOri', 'pivotOriHandle', 'orientJointEnabled', 'interactiveUpdate']
EDITS = {'mode': 0, 'snap': True, 'snapValue': 0.5, 'preserveChildPosition': True, 'tweakMode': True, 'preserveUV': True}

if not cmds.contextInfo(CTX, exists=True):
    cmds.manipMoveContext(CTX)


def read():
    return {f: cmds.manipMoveContext(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.manipMoveContext(CTX, e=True, **EDITS)
out_edited = read()
cmds.manipMoveContext(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
