"""Tool context: Rotate Tool settings through manipRotateContext on Maya's context "Rotate".

The context Modify/Transformation Tools/Rotate Tool starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then mode, snap, snapValue, preserveChildPosition set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"tol": {}, "skip": [], "menu": ['Modify/Transformation Tools/Rotate Tool']}

import maya.cmds as cmds

CTX = 'Rotate'
FLAGS = ['mode', 'snap', 'snapValue', 'snapRelative', 'preserveChildPosition', 'preserveUV', 'tweakMode', 'centerTrackball', 'modifyTranslation', 'useCenterPivot', 'useManipPivot', 'useObjectPivot', 'xformConstraint', 'pinPivot']
EDITS = {'mode': 1, 'snap': True, 'snapValue': 45.0, 'preserveChildPosition': True}

if not cmds.contextInfo(CTX, exists=True):
    cmds.manipRotateContext(CTX)


def read():
    return {f: cmds.manipRotateContext(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.manipRotateContext(CTX, e=True, **EDITS)
out_edited = read()
cmds.manipRotateContext(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
