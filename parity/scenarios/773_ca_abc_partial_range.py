"""AbcExport -frameRange 3 6 of a cube keyed 1 -> 10: imported cache holds before 3 and after 6 (frames 1, 3, 6, 8)."""
PARITY = {"issues": [123], "tol": {"out": 1e-3}, "skip": ["uvs", "edge_ids"]}

import os

import maya.cmds as cmds

ABC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_ca_abc_partial_range.abc")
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

cmds.AbcExport(j="-frameRange 3 6 -root |box -file " + ABC)
cmds.delete(c)
cmds.AbcImport(ABC, mode="import")
out_samples = sample("box", (1, 3, 6, 8))
