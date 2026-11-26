"""Tool context: EP Curve Tool settings through curveEPCtx on Maya's context "curveContextEP".

The context Create/Curve Tools/EP Curve Tool starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then degree, uniform set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"limit": "Blender NURBS curves have uniform knots only: -uniform off (chord length knot spacing) can't be honoured", "tol": {}, "skip": [], "menu": ['Create/Curve Tools/EP Curve Tool']}

import maya.cmds as cmds

CTX = 'curveContextEP'
FLAGS = ['degree', 'uniform', 'bezier']
EDITS = {'degree': 1, 'uniform': False}

if not cmds.contextInfo(CTX, exists=True):
    cmds.curveEPCtx(CTX)


def read():
    return {f: cmds.curveEPCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.curveEPCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.curveEPCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
