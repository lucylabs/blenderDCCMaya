"""AbcExport -worldSpace -uvWrite of a group rotating over 1-10 with a child cube, delete, AbcImport: hierarchy and child world positions at 1, 5, 10."""
PARITY = {"issues": [123], "tol": {"out": 1e-3}, "skip": ["uvs", "edge_ids"]}

import os

import maya.cmds as cmds

ABC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_ca_abc_hierarchy_anim.abc")
for plug in ("AbcExport", "AbcImport"):
    cmds.loadPlugin(plug, quiet=True)

def sample(node, frames):
    out = []
    for f in frames:
        cmds.currentTime(f)
        out.append(cmds.xform(node, q=True, ws=True, t=True) + cmds.xform(node, q=True, ws=True, ro=True))
    return out

c = cmds.polyCube(n="box")[0]
cmds.move(3, 0, 0, c)
g = cmds.group(c, n="grp")
cmds.setKeyframe(g, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(g, attribute="rotateY", t=10, v=90)
cmds.AbcExport(j="-frameRange 1 10 -uvWrite -worldSpace -root |grp -file " + ABC)
cmds.delete(g)
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(r for r in cmds.ls(assemblies=True) if r not in ("persp", "top", "front", "side"))
out_children = cmds.listRelatives("grp", children=True, type="transform")
out_samples = sample("box", (1, 5, 10))
