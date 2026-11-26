"""Tool context: Insert Edge Loop settings through polySelectEditCtx on Maya's context "polySelectEditContext".

The context Mesh Tools/Insert Edge Loop starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then divisions, fixQuads, insertWithEdgeFlow, smoothingAngle, splitType set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"limit": "fixQuads: the kit's Insert Edge Loop always stops where the ring isn't quads (Blender's loop cut), so -fixQuads off can't be honoured", "tol": {}, "skip": [], "menu": ['Mesh Tools/Insert Edge Loop']}

import maya.cmds as cmds

CTX = 'polySelectEditContext'
FLAGS = ['absoluteOffset', 'autoComplete', 'adjustEdgeFlow', 'divisions', 'fixQuads', 'insertWithEdgeFlow', 'mode', 'smoothingAngle', 'splitType', 'useEqualMultiplier']
EDITS = {'divisions': 4, 'fixQuads': False, 'insertWithEdgeFlow': True, 'smoothingAngle': 60.0, 'splitType': 2}

if not cmds.contextInfo(CTX, exists=True):
    cmds.polySelectEditCtx(CTX)


def read():
    return {f: cmds.polySelectEditCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.polySelectEditCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.polySelectEditCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
