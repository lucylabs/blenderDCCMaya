"""Cache > Geometry Cache > Enable All Caches On Selected (EnableAllGeometryCache, default options) of a cached cube."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Cache/Geometry Cache/Enable All Caches On Selected']}

import maya.cmds as cmds
import maya.mel as mel

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b16")
os.makedirs(D, exist_ok=True)
import shutil
C = os.path.join(D, "cache_gc_enableallgeometrycache")
shutil.rmtree(C, ignore_errors=True)
os.makedirs(C)
cmds.playbackOptions(min=1, max=5, animationStartTime=1, animationEndTime=5)
_rule = cmds.workspace(fileRuleEntry="fileCache")
cmds.workspace(fileRule=["fileCache", C])
b = cmds.polyCube(n="box")[0]
bend = cmds.nonLinear(b, type="bend", curvature=0)
cmds.setKeyframe(bend[0], attribute="curvature", t=1, v=0)
cmds.setKeyframe(bend[0], attribute="curvature", t=5, v=90)
cmds.select(b)
mel.eval("geometryCache")
cmds.select(b)
mel.eval("DisableAllGeometryCache")
cmds.select(b)
mel.eval("EnableAllGeometryCache")
out_cf = sorted(cmds.ls(type="cacheFile"))
out_en = [cmds.getAttr(n + ".enable") for n in out_cf]
out_hc = sorted(cmds.ls(type="historySwitch"))
out_hist = sorted(set(cmds.nodeType(n) for n in cmds.listHistory(b) or []))
cmds.workspace(fileRule=["fileCache", _rule])
