import os
D = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
S = {}
HEAD = """import os

import maya.cmds as cmds

ABC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_%s.abc")
for plug in ("AbcExport", "AbcImport"):
    cmds.loadPlugin(plug, quiet=True)
"""
def add(name, doc, parity, body):
    S[name] = '"""%s"""\nPARITY = %s\n\n%s\n%s' % (doc, parity, HEAD % name.split("_", 1)[1], body.strip() + "\n")

SAMPLE = """
def sample(node, frames):
    out = []
    for f in frames:
        cmds.currentTime(f)
        out.append(cmds.xform(node, q=True, ws=True, t=True) + cmds.xform(node, q=True, ws=True, ro=True))
    return out
"""
ANIM = """
c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=10)
cmds.setKeyframe(c, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(c, attribute="rotateY", t=10, v=90)
"""
P = '{"issues": [123], "tol": {"out": 1e-3}, "skip": ["uvs"]}'
add("766_ca_abc_roundtrip_anim", "AbcExport -frameRange 1 10 -root |box of a keyed cube, delete it, AbcImport: names and world position / rotation at frames 1, 5, 10.",
    P, SAMPLE + ANIM + """
cmds.AbcExport(j="-frameRange 1 10 -root |box -file " + ABC)
cmds.delete(c)
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(cmds.ls(assemblies=True))
out_samples = sample("box", (1, 5, 10))
""")
add("767_ca_abc_uvwrite", "AbcExport -uvWrite of a 2 x 2 plane, delete, AbcImport: mesh, UVs and polyEvaluate -uv come back.",
    '{"issues": [123], "tol": {"out": 1e-4}}', """
p = cmds.polyPlane(w=4, h=2, sx=2, sy=2, n="plate")[0]
cmds.move(1, 2, 0, p)
cmds.AbcExport(j="-frameRange 1 1 -uvWrite -root |plate -file " + ABC)
cmds.delete(p)
cmds.AbcImport(ABC, mode="import")
out_uvs = cmds.polyEvaluate("plate", uv=True)
out_counts = cmds.polyEvaluate("plate", v=True, f=True)
""")
add("768_ca_abc_no_uvwrite", "AbcExport without -uvWrite, delete, AbcImport: the plane comes back with no UVs (polyEvaluate -uv 0).",
    '{"issues": [123], "tol": {"out": 1e-4}, "skip": ["uvs"]}', """
p = cmds.polyPlane(w=4, h=2, sx=2, sy=2, n="plate")[0]
cmds.AbcExport(j="-frameRange 1 1 -root |plate -file " + ABC)
cmds.delete(p)
cmds.AbcImport(ABC, mode="import")
out_uvs = cmds.polyEvaluate("plate", uv=True)
out_counts = cmds.polyEvaluate("plate", v=True, f=True)
""")
GRP = """
c = cmds.polyCube(n="box")[0]
cmds.move(0, 2, 0, c)
g = cmds.group(c, n="grp")
cmds.move(5, 0, 0, g)
cmds.rotate(0, 90, 0, g)
"""
add("769_ca_abc_worldspace", "AbcExport -worldSpace -root |grp|box (group moved 5 and rotated 90): imported box is a root at its world position.",
    P, GRP + """
cmds.AbcExport(j="-frameRange 1 1 -worldSpace -root |grp|box -file " + ABC)
cmds.delete(g)
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(cmds.ls(assemblies=True))
out_ws = cmds.xform("box", q=True, ws=True, t=True)
out_ro = cmds.xform("box", q=True, ws=True, ro=True)
out_parent = cmds.listRelatives("box", parent=True)
""")
add("770_ca_abc_no_worldspace", "AbcExport -root |grp|box without -worldSpace: imported box keeps only its local transform (0 2 0).",
    P, GRP + """
cmds.AbcExport(j="-frameRange 1 1 -root |grp|box -file " + ABC)
cmds.delete(g)
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(cmds.ls(assemblies=True))
out_ws = cmds.xform("box", q=True, ws=True, t=True)
out_parent = cmds.listRelatives("box", parent=True)
""")
add("771_ca_abc_strip_namespaces", "AbcExport -stripNamespaces of chr:box, delete, AbcImport: comes back as box.",
    P, """
cmds.namespace(add="chr")
c = cmds.polyCube(n="chr:box")[0]
cmds.move(1, 0, 0, c)
cmds.AbcExport(j="-frameRange 1 1 -stripNamespaces -root |chr:box -file " + ABC)
cmds.delete(c)
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(cmds.ls(assemblies=True))
out_ws = cmds.xform(out_roots[-1], q=True, ws=True, t=True)
""")
add("772_ca_abc_keep_namespaces", "AbcExport of chr:box without -stripNamespaces, delete, AbcImport: the imported name.",
    P, """
cmds.namespace(add="chr")
c = cmds.polyCube(n="chr:box")[0]
cmds.AbcExport(j="-frameRange 1 1 -root |chr:box -file " + ABC)
cmds.delete(c)
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(cmds.ls(assemblies=True))
""")
add("773_ca_abc_partial_range", "AbcExport -frameRange 3 6 of a cube keyed 1 -> 10: imported cache holds before 3 and after 6 (frames 1, 3, 6, 8).",
    P, SAMPLE + ANIM + """
cmds.AbcExport(j="-frameRange 3 6 -root |box -file " + ABC)
cmds.delete(c)
cmds.AbcImport(ABC, mode="import")
out_samples = sample("box", (1, 3, 6, 8))
""")
add("774_ca_abc_hierarchy_anim", "AbcExport -worldSpace -uvWrite of a group rotating over 1-10 with a child cube, delete, AbcImport: hierarchy and child world positions at 1, 5, 10.",
    P, SAMPLE + """
c = cmds.polyCube(n="box")[0]
cmds.move(3, 0, 0, c)
g = cmds.group(c, n="grp")
cmds.setKeyframe(g, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(g, attribute="rotateY", t=10, v=90)
cmds.AbcExport(j="-frameRange 1 10 -uvWrite -worldSpace -root |grp -file " + ABC)
cmds.delete(g)
cmds.AbcImport(ABC, mode="import")
out_roots = sorted(cmds.ls(assemblies=True))
out_children = cmds.listRelatives("grp", children=True, type="transform")
out_samples = sample("box", (1, 5, 10))
""")
for n, src in S.items():
    open(os.path.join(D, n + ".py"), "w").write(src)
print(len(S))
