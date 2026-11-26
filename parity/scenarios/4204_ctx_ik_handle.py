"""Tool context: Create IK Handle settings through ikHandleCtx on Maya's context "ikHandleContext".

The context Skeleton/Create IK Handle starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then solverTypeH, stickyH, priorityH, weightH, poWeightH, snapHandleH set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"limit": "Blender's IK has no priority, position / orientation weight (poWeightH), sticky or snap-handle setting: those flags keep Maya's factory values", "tol": {}, "skip": [], "menu": ['Skeleton/Create IK Handle']}

import maya.cmds as cmds

CTX = 'ikHandleContext'
FLAGS = ['autoPriorityH', 'forceSolverH', 'priorityH', 'poWeightH', 'stickyH', 'snapHandleH', 'solverTypeH', 'weightH']
EDITS = {'solverTypeH': 'ikSCsolver', 'stickyH': 'sticky', 'priorityH': 2, 'weightH': 0.5, 'poWeightH': 0.5, 'snapHandleH': False}

if not cmds.contextInfo(CTX, exists=True):
    cmds.ikHandleCtx(CTX)


def read():
    return {f: cmds.ikHandleCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.ikHandleCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.ikHandleCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
