"""Tool context: Create IK Spline Handle settings through ikSplineHandleCtx on Maya's context "ikSplineHandleContext".

The context Skeleton/Create IK Spline Handle starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then numSpans, simplifyCurve, rootTwistMode, twistType, createCurve set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"limit": "the kit's IK spline has no root twist mode and no curve simplification (rootTwistMode, simplifyCurve keep Maya's factory values)", "tol": {}, "skip": [], "menu": ['Skeleton/Create IK Spline Handle']}

import maya.cmds as cmds

CTX = 'ikSplineHandleContext'
FLAGS = ['createCurve', 'createRootAxis', 'numSpans', 'parentCurve', 'rootOnCurve', 'rootTwistMode', 'simplifyCurve', 'snapCurve', 'twistType']
EDITS = {'numSpans': 3, 'simplifyCurve': False, 'rootTwistMode': True, 'twistType': 'easeIn', 'createCurve': False}

if not cmds.contextInfo(CTX, exists=True):
    cmds.ikSplineHandleCtx(CTX)


def read():
    return {f: cmds.ikSplineHandleCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.ikSplineHandleCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.ikSplineHandleCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
