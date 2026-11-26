"""Tool context: Create Joints settings through jointCtx on Maya's context "jointContext".

The context Skeleton/Create Joints starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then autoJointOrient, secondaryAxisOrient, degreeOfFreedomJ, createIKHandle, symmetry set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"limit": "the kit's Joint Tool always aims joints along X (autoJointOrient yzx keeps xyz) and has no degrees of freedom or symmetry while placing joints (degreeOfFreedomJ, symmetry keep Maya's factory values)", "tol": {}, "skip": [], "menu": ['Skeleton/Create Joints']}

import maya.cmds as cmds

CTX = 'jointContext'
FLAGS = ['autoJointOrient', 'secondaryAxisOrient', 'degreeOfFreedomJ', 'createIKHandle', 'jointAutoLimits', 'largeBoneLength', 'largeBoneRadius', 'smallBoneLength', 'smallBoneRadius', 'scaleCompensateJ', 'autoOrientSecondaryAxis', 'symmetry', 'symmetryAxis', 'snapHandleH', 'solverTypeH', 'variableBoneSize']
EDITS = {'autoJointOrient': 'yzx', 'secondaryAxisOrient': 'zup', 'degreeOfFreedomJ': 'xz', 'createIKHandle': True, 'symmetry': True}

if not cmds.contextInfo(CTX, exists=True):
    cmds.jointCtx(CTX)


def read():
    return {f: cmds.jointCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.jointCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.jointCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
