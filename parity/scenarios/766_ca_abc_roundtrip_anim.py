"""AbcExport -frameRange 1 10 -root |box of a keyed cube, delete it, AbcImport: names and world position / rotation at frames 1, 5, 10."""
PARITY = {"issues": [123], "tol": {"out": 1e-3}, "skip": ["uvs", "edge_ids"]}

import os

import maya.cmds as cmds

ABC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_ca_abc_roundtrip_anim.abc")
for plug in ("AbcExport", "AbcImport"):
    cmds.loadPlugin(plug, quiet=True)

def sample(node, frames):
    out = []
    for f in frames:
        cmds.currentTime(f)
        out.append(cmds.xform(node, q=True, ws=True, t=True) + cmds.xform(node, q=True, ws=True, ro=True))
    return out

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=10)
cmds.setKeyframe(c, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(c, attribute="rotateY", t=10, v=90)

cmds.AbcExport(j="-frameRange 1 10 -root |box -file " + ABC)
cmds.delete(c)
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(r for r in cmds.ls(assemblies=True) if r not in ("persp", "top", "front", "side"))
out_samples = sample("box", (1, 5, 10))
