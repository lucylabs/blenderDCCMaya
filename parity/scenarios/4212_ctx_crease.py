"""Tool context: Crease Tool settings through polyCreaseCtx on Maya's context "polyCreaseContext".

The context Mesh Tools/Crease Tool starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then extendSelection, relative set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"limit": "the kit's Crease Tool has no Extend to creased components selection option (extendSelection stays off)", "tol": {}, "skip": [], "menu": ['Mesh Tools/Crease Tool']}

import maya.cmds as cmds

CTX = 'polyCreaseContext'
FLAGS = ['extendSelection', 'relative']
EDITS = {'extendSelection': True, 'relative': True}

if not cmds.contextInfo(CTX, exists=True):
    cmds.polyCreaseCtx(CTX)


def read():
    return {f: cmds.polyCreaseCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.polyCreaseCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.polyCreaseCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
