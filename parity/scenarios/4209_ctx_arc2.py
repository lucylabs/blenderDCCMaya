"""Tool context: Two Point Circular Arc settings through twoPointArcCtx on Maya's context "twoPointArcContext".

The context Create/Curve Tools/Two Point Circular Arc starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then degree, spans set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"tol": {}, "skip": [], "menu": ['Create/Curve Tools/Two Point Circular Arc']}

import maya.cmds as cmds

CTX = 'twoPointArcContext'
FLAGS = ['degree', 'spans']
EDITS = {'degree': 1, 'spans': 4}

if not cmds.contextInfo(CTX, exists=True):
    cmds.twoPointArcCtx(CTX)


def read():
    return {f: cmds.twoPointArcCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.twoPointArcCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.twoPointArcCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
