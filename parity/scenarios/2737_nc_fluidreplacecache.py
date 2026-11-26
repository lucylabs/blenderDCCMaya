"""nCache > Replace Caches > Maya Fluid (fluidReplaceCache, default options) of a cached 3D container."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCache/Replace Caches/Maya Fluid']}

import maya.cmds as cmds
import maya.mel as mel

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b16")
os.makedirs(D, exist_ok=True)
import shutil
C = os.path.join(D, "cache_nc_fluidreplacecache")
shutil.rmtree(C, ignore_errors=True)
os.makedirs(C)
cmds.playbackOptions(min=1, max=5, animationStartTime=1, animationEndTime=5)
_rule = cmds.workspace(fileRuleEntry="fileCache")
cmds.workspace(fileRule=["fileCache", C])
mel.eval("Create3DContainer")
fs = cmds.ls(type="fluidShape")[0]
ft = cmds.listRelatives(fs, parent=True)[0]
cmds.select(ft)
mel.eval("CreateFluidCache")
cmds.select(ft)
mel.eval("fluidReplaceCache")
out_cf = sorted(cmds.ls(type="cacheFile"))
out_en = [cmds.getAttr(n + ".enable") for n in out_cf]
out_hc = sorted(cmds.ls(type="historySwitch"))
cmds.workspace(fileRule=["fileCache", _rule])
