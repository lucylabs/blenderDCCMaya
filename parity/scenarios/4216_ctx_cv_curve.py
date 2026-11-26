"""Tool context: CV Curve Tool settings through curveCVCtx on Maya's context "curveContextCV".

The context Create/Curve Tools/CV Curve Tool starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then degree, uniform set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"limit": "Blender NURBS curves have uniform knots only: -uniform off (chord length knot spacing) can't be honoured", "tol": {}, "skip": [], "menu": ['Create/Curve Tools/CV Curve Tool']}

import maya.cmds as cmds

CTX = 'curveContextCV'
FLAGS = ['degree', 'uniform', 'bezier']
EDITS = {'degree': 1, 'uniform': False}

if not cmds.contextInfo(CTX, exists=True):
    cmds.curveCVCtx(CTX)


def read():
    return {f: cmds.curveCVCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.curveCVCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.curveCVCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
