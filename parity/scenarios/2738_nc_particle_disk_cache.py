"""nCache > Create Particle Disk Cache (CreateParticleDiskCache, default options) of a particle emitter."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCache/Create Particle Disk Cache']}

import maya.cmds as cmds
import maya.mel as mel

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b16")
os.makedirs(D, exist_ok=True)
import shutil
C = os.path.join(D, "cache_pdc")
shutil.rmtree(C, ignore_errors=True)
os.makedirs(C)
cmds.playbackOptions(min=1, max=5, animationStartTime=1, animationEndTime=5)
_rule = cmds.workspace(fileRuleEntry="fileCache")
cmds.workspace(fileRule=["fileCache", C])
mel.eval("NCreateEmitter")
mel.eval("CreateParticleDiskCache")
out_pdc = cmds.dynGlobals(q=True, active=True) if hasattr(cmds, "dynGlobals") else None
out_dg = cmds.ls(type="dynGlobals")
cmds.workspace(fileRule=["fileCache", _rule])
