"""Tool context: Scale Tool settings through manipScaleContext on Maya's context "Scale".

The context Modify/Transformation Tools/Scale Tool starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then mode, snap, snapValue, preventNegativeScale set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"limit": "Blender's scale Step Snap is a fixed 0.1 (snapValue can't be set: 1.0 / 0.25 read 0.1)", "tol": {}, "skip": [], "menu": ['Modify/Transformation Tools/Scale Tool']}

import maya.cmds as cmds

CTX = 'Scale'
FLAGS = ['mode', 'snap', 'snapValue', 'snapRelative', 'preserveChildPosition', 'preserveUV', 'tweakMode', 'preventNegativeScale', 'useManipPivot', 'useObjectPivot', 'xformConstraint']
EDITS = {'mode': 2, 'snap': True, 'snapValue': 0.25, 'preventNegativeScale': False}

if not cmds.contextInfo(CTX, exists=True):
    cmds.manipScaleContext(CTX)


def read():
    return {f: cmds.manipScaleContext(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.manipScaleContext(CTX, e=True, **EDITS)
out_edited = read()
cmds.manipScaleContext(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
