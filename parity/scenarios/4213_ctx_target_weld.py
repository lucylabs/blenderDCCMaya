"""Tool context: Target Weld settings through targetWeldCtx on Maya's context "polyMergeVertexContext".

The context Mesh Tools/Target Weld starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then mergeToCenter, preserveUV set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"tol": {}, "skip": [], "menu": ['Mesh Tools/Target Weld']}

import maya.cmds as cmds

CTX = 'polyMergeVertexContext'
FLAGS = ['mergeToCenter', 'preserveUV']
EDITS = {'mergeToCenter': 1, 'preserveUV': False}

if not cmds.contextInfo(CTX, exists=True):
    cmds.targetWeldCtx(CTX)


def read():
    return {f: cmds.targetWeldCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.targetWeldCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.targetWeldCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
