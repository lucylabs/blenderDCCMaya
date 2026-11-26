"""Tool context: Pencil Curve Tool settings through curveSketchCtx on Maya's context "pencilContext".

The context Create/Curve Tools/Pencil Curve Tool starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then degree set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"tol": {}, "skip": [], "menu": ['Create/Curve Tools/Pencil Curve Tool']}

import maya.cmds as cmds

CTX = 'pencilContext'
FLAGS = ['degree']
EDITS = {'degree': 1}

if not cmds.contextInfo(CTX, exists=True):
    cmds.curveSketchCtx(CTX)


def read():
    return {f: cmds.curveSketchCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.curveSketchCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.curveSketchCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
