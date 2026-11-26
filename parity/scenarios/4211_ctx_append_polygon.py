"""Tool context: Append to Polygon settings through polyAppendFacetCtx on Maya's context "polyAppendFacetContext".

The context Mesh Tools/Append to Polygon starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then subdivision, planarConstraint, rotate set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"tol": {}, "skip": [], "menu": ['Mesh Tools/Append to Polygon']}

import maya.cmds as cmds

CTX = 'polyAppendFacetContext'
FLAGS = ['maximumNumberOfPoints', 'planarConstraint', 'rotate', 'subdivision', 'texture', 'append']
EDITS = {'subdivision': 2, 'planarConstraint': True, 'rotate': True}

if not cmds.contextInfo(CTX, exists=True):
    cmds.polyAppendFacetCtx(CTX)


def read():
    return {f: cmds.polyAppendFacetCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.polyAppendFacetCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.polyAppendFacetCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
