"""Tool context: Create Polygon settings through polyCreateFacetCtx on Maya's context "polyCreateFacetContext".

The context Mesh Tools/Create Polygon starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then subdivision, texture, planarConstraint, maximumNumberOfPoints set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"tol": {}, "skip": [], "menu": ['Mesh Tools/Create Polygon']}

import maya.cmds as cmds

CTX = 'polyCreateFacetContext'
FLAGS = ['maximumNumberOfPoints', 'planarConstraint', 'subdivision', 'texture']
EDITS = {'subdivision': 3, 'texture': 2, 'planarConstraint': True, 'maximumNumberOfPoints': 4}

if not cmds.contextInfo(CTX, exists=True):
    cmds.polyCreateFacetCtx(CTX)


def read():
    return {f: cmds.polyCreateFacetCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.polyCreateFacetCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.polyCreateFacetCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
