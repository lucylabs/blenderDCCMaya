"""nCache > Enable All Caches on Selected (EnableAllCaches, default options) of a cached cloth."""
PARITY = {'limit': "the cloth's points are Blender's cloth solve, not Maya's Nucleus (free fall of the 2 x 2 plane by frame 5: Maya 0.1366, ours 0.0785; Nucleus air drag and substeps differ); the cache nodes (cacheFile / cacheBlend / historySwitch), enable states, history, selection and queries match", 'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['nCache/Enable All Caches on Selected']}

import maya.cmds as cmds
import maya.mel as mel

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b16")
os.makedirs(D, exist_ok=True)
import shutil
C = os.path.join(D, "cache_nc_enableallcaches")
shutil.rmtree(C, ignore_errors=True)
os.makedirs(C)
cmds.playbackOptions(min=1, max=5, animationStartTime=1, animationEndTime=5)
_rule = cmds.workspace(fileRuleEntry="fileCache")
cmds.workspace(fileRule=["fileCache", C])
pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.select(pl)
mel.eval("nClothCache")
cmds.select(pl)
mel.eval("DisableAllCaches")
cmds.select(pl)
mel.eval("EnableAllCaches")
out_cf = sorted(cmds.ls(type="cacheFile"))
out_en = [cmds.getAttr(n + ".enable") for n in out_cf]
out_hc = sorted(cmds.ls(type="historySwitch"))
out_cb = sorted(cmds.ls(type="cacheBlend"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
cmds.workspace(fileRule=["fileCache", _rule])
