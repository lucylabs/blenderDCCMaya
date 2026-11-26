"""Tool context: Sculpt Tool settings through sculptMeshCacheCtx on Maya's context "sculptMeshCacheContext".

The context Mesh Tools/Sculpting Tools/Sculpt Tool starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then size, strength, inverted, mirror, useSteadyStroke set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {"limit": "inverted / useSteadyStroke are settings of the active sculpt brush (Blender keeps them per brush asset); the parity scene has no sculpt brush active, so they keep Maya's factory values", "tol": {}, "skip": [], "menu": ['Mesh Tools/Sculpting Tools/Sculpt Tool']}

import maya.cmds as cmds

CTX = 'sculptMeshCacheContext'
FLAGS = ['size', 'strength', 'inverted', 'useGlobalSize', 'useScreenSpace', 'buildUpRate', 'falloffType', 'mirror', 'wholeStroke', 'updatePlane', 'useSteadyStroke', 'steadyStrokeDistance', 'minSize', 'minStrength', 'direction', 'orientToSurface']
EDITS = {'size': 10.0, 'strength': 50.0, 'inverted': True, 'mirror': 1, 'useSteadyStroke': True}

if not cmds.contextInfo(CTX, exists=True):
    cmds.sculptMeshCacheCtx(CTX)


def read():
    return {f: cmds.sculptMeshCacheCtx(CTX, q=True, **{f: True}) for f in FLAGS}


out_default = read()
cmds.sculptMeshCacheCtx(CTX, e=True, **EDITS)
out_edited = read()
cmds.sculptMeshCacheCtx(CTX, e=True, **{k: out_default[k] for k in EDITS})
out_restored = read()
