"""Trax Editor > Create > Geometry Cache (geometryCache, default options) of a bent, keyed cube."""
PARITY = {'tol': {'pos': 0.001, 'out': 0.001}, 'skip': ['uvs'], 'menu': ['Trax Editor/Create/Geometry Cache']}

import maya.cmds as cmds
import maya.mel as mel

import os
import shutil
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b18")
C = os.path.join(D, "trax_gc")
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
mel.eval('geometryCache')
out_cf = sorted(cmds.ls(type="cacheFile"))
out_en = [cmds.getAttr(n + ".enable") for n in out_cf]
out_hc = sorted(cmds.ls(type="historySwitch"))
cmds.currentTime(3)
out_p3 = [round(v, 4) for v in cmds.pointPosition(b + ".vtx[2]", world=True)]
cmds.currentTime(1)
cmds.workspace(fileRule=["fileCache", _rule])
